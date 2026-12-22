# Quizly – Vom YouTube-Video zum Quiz

> **Persönliches Lernprojekt · In Entwicklung**
>
> Dieses Repository dient ausschließlich Lern- und Übungszwecken. Das Backend ist für lokale Tests gedacht und nicht für den produktiven Einsatz ausgelegt.

Mit Quizly entwickle ich ein Backend, das aus einem YouTube-Video ein deutschsprachiges Quiz mit zehn Fragen und jeweils vier Antwortmöglichkeiten erstellen soll. Das Projekt ist meine eigene Umsetzung einer Übungsaufgabe der Developer Akademie.

## Was ich dabei lerne

Ich übe, wie ich eine REST-API mit Django und Django REST Framework aufbaue, Benutzer authentifiziere und Daten aus verschiedenen Quellen zusammenführe. Besonders interessiert mich, wie sich KI-generierte Antworten prüfen lassen, bevor sie in der Datenbank landen.

Ein Beispiel aus meinem ersten Quiz zeigt, warum das wichtig ist. In dem Video wurde eine Skulptur auf **2.000 Euro** geschätzt. Das höchste Gebot lag bei **2.650 Euro**. Der Besitzer entschied sich gegen den Verkauf. Die Frage „Für wie viel wurde sie verkauft?“ würde also von einer falschen Annahme ausgehen.

## Wie aus einem Video Fragen entstehen

1. **yt-dlp und FFmpeg** laden die Audiospur herunter und wandeln sie in eine MP3-Datei um.
2. **Whisper** transkribiert die Aufnahme lokal auf meinem Rechner.
3. **Google Gemini** erhält das Transkript und erstellt daraus Fragen, Antwortmöglichkeiten und Lösungen im vorgegebenen JSON-Format.
4. **Pydantic** prüft, ob das Quiz genau zehn Fragen enthält, jede Frage vier unterschiedliche Optionen hat und die angegebene Lösung darunter ist.

Diese Prüfungen sichern die Struktur des Quiz. Ob eine Frage den Inhalt des Videos korrekt wiedergibt, muss ich gesondert beurteilen.

## Aktueller Stand

Die [Datenmodelle](quiz_app/models.py) für Quizze, Fragen und Antwortmöglichkeiten sowie die [Pydantic-Schemas](quiz_app/api/schemas.py) sind vorhanden. Download, Transkription und Quizgenerierung habe ich einzeln getestet. Als Nächstes verbinde ich die Schritte in einem API-Endpunkt und speichere die geprüften Quizze in der Datenbank.

Die [Authentifizierung](auth_app/api/urls.py) ist bereits implementiert. Dafür verwende ich SimpleJWT und HttpOnly-Cookies.

| Methode | Endpunkt | Funktion |
| --- | --- | --- |
| `POST` | `/api/register/` | Benutzerkonto erstellen |
| `POST` | `/api/login/` | Anmelden und Token-Cookies setzen |
| `POST` | `/api/refresh/` | Access-Token erneuern |
| `POST` | `/api/logout/` | Abmelden, Cookies löschen und Refresh-Token sperren |

## Hinweise zu den Tests

Für den Audiotest eignen sich eigene Videos oder Inhalte, die zum Download und zur Verarbeitung freigegeben sind. Für die Quizgenerierung wird das Transkript an Google Gemini übermittelt. Verwende dafür nur Inhalte, die du mit diesem Dienst teilen darfst.

Der Gemini-Test benötigt einen eigenen API-Schlüssel in der Umgebungsvariablen `GEMINI_API_KEY`. Zugangsdaten gehören weder in den Quellcode noch ins Repository.
