"""Fetch available captions for personal, authorized study. No API key needed."""
import json
from pathlib import Path
import time
from youtube_transcript_api import YouTubeTranscriptApi

ROOT = Path(__file__).resolve().parent
TARGET = ROOT / 'knowledge' / 'transcripts'

def main():
    TARGET.mkdir(parents=True, exist_ok=True)
    sources = json.loads((ROOT / 'knowledge' / 'sources.json').read_text(encoding='utf-8'))
    api = YouTubeTranscriptApi()
    statuses = []
    for source in sources:
        path = TARGET / source.get('local_file', source['id'] + '.txt')
        entry = {'id': source['id'], 'title': source['title']}
        if source['kind'] != 'youtube' and 'local_file' in source:
            entry['local_file'] = source['local_file']
            if path.is_file() and path.read_text(encoding='utf-8-sig').strip():
                status = 'present'
                if 'coverage' in source:
                    entry['coverage'] = source['coverage']
                    entry['coverage_note'] = source['coverage_note']
                    status = f"present ({source['coverage']})"
            else:
                status = 'manual reading required'
        elif path.exists() and path.stat().st_size:
            status = 'existing file (not overwritten)'
        elif source['kind'] != 'youtube':
            status = 'manual reading required'
        else:
            try:
                rows = api.fetch(source['video_id'], languages=['en', 'en-US', 'en-GB'])
                lines = [f"[{int(r.start)//60:02}:{int(r.start)%60:02}] {r.text.replace(chr(10), ' ')}" for r in rows]
                if not lines:
                    raise ValueError('empty transcript')
                path.write_text(source['title'] + '\n' + source['url'] + '\n\n' + '\n'.join(lines), encoding='utf-8')
                status = 'downloaded'
            except Exception as exc:
                status = f'manual transcript needed ({type(exc).__name__})'
            time.sleep(2)
        statuses.append({**entry, 'status': status})
        print(source['id'], source['title'], '-', status, flush=True)
    (TARGET / 'status.json').write_text(json.dumps(statuses, indent=2), encoding='utf-8')
    print('Finished. Review status.json and add missing material manually.')

if __name__ == '__main__':
    main()
