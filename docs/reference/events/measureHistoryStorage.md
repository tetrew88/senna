# Référence : events et erreurs, `measureHistoryStorage`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### measureHistoryStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryStorageEvent`](../../../classes/events/measureHistoryEvents/measureHistoryStorageEvents/measureHistoryStorageEvent.py) | `ClassStorageEvent`, `MeasureHistoryEvent` | measure history storage event |  | 0 |
| [`MeasureHistoryLoaded`](../../../classes/events/measureHistoryEvents/measureHistoryStorageEvents/measureHistoryLoaded.py) | `MeasureHistoryStorageEvent` | measure history loaded |  | 0 |
| [`MeasureHistoryRegistered`](../../../classes/events/measureHistoryEvents/measureHistoryStorageEvents/measureHistoryRegistered.py) | `MeasureHistoryStorageEvent` | measure history registered |  | 0 |
| [`MeasureHistorySaved`](../../../classes/events/measureHistoryEvents/measureHistoryStorageEvents/measureHistorySaved.py) | `MeasureHistoryStorageEvent` | measure history saved |  | 0 |
| [`MeasureHistoryUnregistered`](../../../classes/events/measureHistoryEvents/measureHistoryStorageEvents/measureHistoryUnregistered.py) | `MeasureHistoryStorageEvent` | measure history unregistered |  | 0 |

## Erreurs

### measureHistoryStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryStorageError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStorageErrors/measureHistoryStorageError.py) | `ClassStorageError`, `MeasureHistoryError` | measure history storage error | 500 | 2 |
| [`FailedLoadMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStorageErrors/failedLoadMeasureHistory.py) | `MeasureHistoryStorageError` | failed load measure history | 500 | 2 |
| [`FailedRegisterMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStorageErrors/failedRegisterMeasureHistory.py) | `MeasureHistoryStorageError` | failed register measure history | 500 | 2 |
| [`FailedSaveMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStorageErrors/failedSaveMeasureHistory.py) | `MeasureHistoryStorageError` | failed save measure history | 500 | 2 |
| [`FailedUnregisterMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStorageErrors/failedUnregisterMeasureHistory.py) | `MeasureHistoryStorageError` | failed unregister measure history | 500 | 2 |
