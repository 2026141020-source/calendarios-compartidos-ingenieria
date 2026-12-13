"""Comprueba la coherencia del ejemplo ICS y CSV, no una validación integral de RFC ni de servicios externos."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import csv

root = Path(__file__).resolve().parents[1]
raw = (root / 'ejemplos/cronograma.ics').read_bytes()
assert raw.endswith(b'\r\n'), 'Debe terminar con CRLF'
lines = raw.split(b'\r\n')
assert all(len(line) <= 75 for line in lines), 'Línea superior a 75 bytes'
logical = []
for line in lines:
    if line.startswith((b' ', b'\t')):
        logical[-1] += line[1:]
    elif line:
        logical.append(line)
text = [line.decode('utf-8') for line in logical]
assert text[0] == 'BEGIN:VCALENDAR' and text[-1] == 'END:VCALENDAR'
assert 'VERSION:2.0' in text and any(x.startswith('PRODID:') for x in text)

def unescape(s):
    out = ''
    i = 0
    while i < len(s):
        if s[i] == '\\' and i + 1 < len(s):
            i += 1
            out += '\n' if s[i] in 'nN' else s[i]
        else:
            out += s[i]
        i += 1
    return out

calendar = {}
event = None
for line in text:
    if line == 'BEGIN:VEVENT':
        assert event is None
        event = {}
    elif line == 'END:VEVENT':
        assert event is not None
        for prop in ['UID','DTSTAMP','DTSTART','DTEND','SUMMARY','DESCRIPTION']:
            assert prop in event, f'Falta {prop}'
        uid = event['UID']
        assert uid not in calendar, f'UID repetido: {uid}'
        assert event['DTSTART'] < event['DTEND'], 'Duración inválida'
        calendar[uid] = event
        event = None
    elif event is not None:
        key, value = line.split(':', 1)
        event[key] = value
assert event is None
with (root / 'ejemplos/actividades.csv').open(encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f))
assert len(rows) == len(calendar) == 7
assert len({r['uid'] for r in rows}) == 7
local = timezone(timedelta(hours=-5))
def utc(date, time):
    return datetime.fromisoformat(date+'T'+time).replace(tzinfo=local).astimezone(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
for row in rows:
    ev = calendar[row['uid']]
    assert ev['DTSTART'] == utc(row['fecha'], row['inicio'])
    assert ev['DTEND'] == utc(row['fecha'], row['fin'])
    assert unescape(ev['SUMMARY']) == row['actividad']
    assert unescape(ev['DESCRIPTION']) == row['descripcion']+' Responsable: '+row['rol']
print('OK: 7 eventos; identificadores, títulos, descripciones, horarios UTC y CSV coherentes.')
