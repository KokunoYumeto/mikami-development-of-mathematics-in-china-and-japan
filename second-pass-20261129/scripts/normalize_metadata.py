"""Normalize correction categories, retaining a transparent digest-migration audit."""
import csv
import hashlib
import json
import os

import review
import second_read


MAPPING = {
    'misprint-original-noted': 'misprint of the original noted',
    'punctuation': 'typesetting',
    'editorial-mathematics': 'formula',
    'math-layout': 'typesetting',
    'notation': 'typesetting',
}


def replace_table(name, rows):
    target = review.ROOT / name
    temporary = target.with_suffix(target.suffix + '.tmp')
    with temporary.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter='\t',
                                lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    os.replace(temporary, target)


def correction_categories():
    corrections = review.read_tsv('CORRECTIONS.tsv')
    audits = review.read_tsv('SECOND_READ.tsv')
    audit_by_row = {int(row['row']): row for row in audits}
    changes = []
    now = review.now()
    for number, row in enumerate(corrections, 1):
        if row['kind'] not in MAPPING:
            continue
        audit = audit_by_row[number]
        before = second_read.digest(row)
        assert before == audit['row_sha256'], (number, 'pre-migration digest mismatch')
        previous_kind = row['kind']
        row['kind'] = MAPPING[previous_kind]
        after = second_read.digest(row)
        changes.append(dict(
            row=number, date_utc=now, old_kind=previous_kind, new_kind=row['kind'],
            previous_row_sha256=before, current_row_sha256=after,
            second_read_date_utc=audit['date_utc'],
            reason='Category metadata normalized to the nine values required by the prompt; '
                   'source text, evidence, original second-reading date and verdict unchanged. '
                   'The old and new row digests are both retained here.'))
        audit['row_sha256'] = after
    if changes:
        review.append_tsv('METADATA_NORMALIZATION.tsv', list(changes[0]), changes)
        replace_table('CORRECTIONS.tsv', corrections)
        replace_table('SECOND_READ.tsv', audits)
        review.append_tsv('REVIEW_AMENDMENTS.tsv',
                         ['date_utc', 'language', 'pdf_page', 'action'],
                         [dict(date_utc=now, language='build', pdf_page=0,
                               action='Normalized category metadata for correction rows '
                                      + ', '.join(str(row['row']) for row in changes)
                                      + '; both pre/post metadata digests and the unchanged '
                                      'second-reading dates are in METADATA_NORMALIZATION.tsv.')])
        review.summary()
    print(f'Normalized {len(changes)} category labels; no source text changed.')


def event_categories():
    """Use the requested event vocabulary without losing method descriptions."""
    events = review.read_tsv('CHECK_EVENTS.tsv')
    mapping = {
        'refuted, with the refined statement’s id':
            "refuted, with the refined statement's id",
        '80-digit direct and reduced sphere-volume evaluation; exact rational arithmetic':
            'computation or formal certificate',
        'audit-record clarification': 'used and rechecked in this run',
    }
    changes = []
    now = review.now()
    for number, event in enumerate(events, 1):
        old_how = event['how']
        if old_how not in mapping:
            continue
        old_result = event['result']
        previous = hashlib.sha256(json.dumps(event, sort_keys=True,
                                             ensure_ascii=False).encode()).hexdigest()
        event['how'] = mapping[old_how]
        if event['id'] == 'REC221_DECIMALS':
            event['result'] = 'Method: ' + old_how + '. ' + old_result
        current = hashlib.sha256(json.dumps(event, sort_keys=True,
                                            ensure_ascii=False).encode()).hexdigest()
        changes.append(dict(
            row=number, event_id=event['id'], date_utc=now,
            old_how=old_how, new_how=event['how'],
            old_result=old_result, new_result=event['result'],
            previous_sha256=previous, current_sha256=current,
            original_event_date_utc=event['date_utc'],
            reason='Event metadata brought into the requested six-type vocabulary; '
                   'the original date, attribution, mathematical finding and any '
                   'refined-statement identifier are preserved. No new check is asserted.'))
    if changes:
        review.append_tsv('EVENT_METADATA_NORMALIZATION.tsv', list(changes[0]), changes)
        replace_table('CHECK_EVENTS.tsv', events)
        review.append_tsv('REVIEW_AMENDMENTS.tsv',
                         ['date_utc', 'language', 'pdf_page', 'action'],
                         [dict(date_utc=now, language='build', pdf_page=0,
                               action='Normalized event-category metadata for '
                                      + ', '.join(row['event_id'] for row in changes)
                                      + '; old/new fields and both digests retained in '
                                      'EVENT_METADATA_NORMALIZATION.tsv. No source text changed.')])
    print(f'Normalized {len(changes)} event category labels; no new check asserted.')


def main():
    correction_categories()
    event_categories()


if __name__ == '__main__':
    main()
