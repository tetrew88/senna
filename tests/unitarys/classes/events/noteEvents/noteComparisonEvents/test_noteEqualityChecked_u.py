"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteComparisonEvents.noteEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_noteEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the NoteEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = NoteEqualityChecked
    target = NoteTarget()
    mothers = (NoteComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "noteComparisonEvent",
        "event": "note equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note equality checked event",
        "classDescription": "class contained all basic information/functinality of a note equality checked event"
    }
