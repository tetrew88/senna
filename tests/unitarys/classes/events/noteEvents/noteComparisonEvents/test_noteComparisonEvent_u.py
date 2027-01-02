"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteComparisonEvents.noteComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_noteComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the NoteComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = NoteComparisonEvent
    target = NoteTarget()
    mothers = (ClassComparisonEvent, NoteEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "noteComparisonEvent",
        "event": "note comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note comparison event",
        "classDescription": "class contained all basic information/functinality of a note comparison event"
    }
