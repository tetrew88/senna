"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteComparisonEvents.noteDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_noteDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the NoteDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = NoteDiffChecked
    target = NoteTarget()
    mothers = (NoteComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "noteComparisonEvent",
        "event": "note diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note diff checked event",
        "classDescription": "class contained all basic information/functinality of a note diff checked event"
    }
