"""Project-specific semantic checks; not a general JSON Schema validator."""
import json
import sys
from datetime import date


def check(report):
    errors = []
    if not isinstance(report, dict):
        return ['report must be an object']
    if report.get('schema_version') != '1.0':
        errors.append('unsupported schema_version')
    if report.get('mode') not in ('job-decode', 'business-insight', 'career-explore'):
        errors.append('invalid mode')
    if report.get('depth') not in ('quick', 'standard', 'deep'):
        errors.append('invalid depth')
    sources = report.get('sources')
    if not isinstance(sources, list):
        return errors + ['sources must be an array']
    ids = set()
    for source in sources:
        if not isinstance(source, dict) or not isinstance(source.get('id'), str):
            errors.append('invalid source'); continue
        sid = source['id']
        if not sid or sid in ids:
            errors.append('empty or duplicate source id: ' + sid)
        ids.add(sid)
        if not source.get('locator'):
            errors.append('source requires locator: ' + sid)
        try:
            date.fromisoformat(source.get('accessed_at', ''))
        except (ValueError, TypeError):
            errors.append('invalid source date: ' + sid)
    sections = report.get('sections')
    if not isinstance(sections, list) or not sections:
        return errors + ['sections must be a nonempty array']
    for section in sections:
        if not isinstance(section, dict) or not isinstance(section.get('claims'), list):
            errors.append('invalid section'); continue
        for claim in section['claims']:
            if not isinstance(claim, dict):
                errors.append('invalid claim'); continue
            kind = claim.get('kind')
            if kind not in ('JD', 'SOURCE', 'INFERENCE', 'SIMULATION', 'UNKNOWN'):
                errors.append('invalid evidence kind')
            refs = claim.get('source_ids')
            if not isinstance(refs, list) or any(not isinstance(x, str) for x in refs):
                errors.append('invalid source_ids'); continue
            if kind in ('JD', 'SOURCE') and not refs:
                errors.append('factual claim requires a source')
            if set(refs) - ids:
                errors.append('dangling source reference')
    return errors


if __name__ == '__main__':
    try:
        with open(sys.argv[1], encoding='utf-8') as handle:
            errors = check(json.load(handle))
    except (IndexError, OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr); sys.exit(2)
    print('\n'.join(errors) if errors else 'Project semantic checks passed (not full JSON Schema validation).')
    sys.exit(bool(errors))
