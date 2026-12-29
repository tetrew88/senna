# Référence : events et erreurs, `base`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### events

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`Event`](../../../classes/events/event.py) | `MainClass`, `Exception` | event |  | 0 |
| [`UnknownEvent`](../../../classes/events/unknownEvent.py) | `Event` | unknown event |  | 0 |

Attributs ajoutés par `Event` :

- `eventId` : id of the event (int)
- `eventType` : type of the event, by default its family (str)
- `event` : short text of what happened, it is also the message of the exception (str)
- `subEvent` : free text used for give more precision on the event (str)
- `eventDatetime` : datetime of the event, in UTC (datetime) (readonly)
- `eventCode` : code of the event, see the error code values of globalValues.py (int (0: no code))
- `eventLevel` : level of the event (int (0: default, 1: low, 2: medium, 3: high))
- `processed` : allow to know if the event was processed, see treat and untreat (bool)
- `strEventDatetime` : text in the local time of the computer (str) (readonly)
- `eventDatetimeIsoFormat` : iso text in UTC, used for save and transmit the datetime (str) (readonly)

## Erreurs

### errors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`Error`](../../../classes/events/errors/error.py) | `Event` | error |  | 0 |
| [`UnknownError`](../../../classes/events/errors/unknownError.py) | `UnknownEvent`, `Error` | unknown error |  | 0 |
