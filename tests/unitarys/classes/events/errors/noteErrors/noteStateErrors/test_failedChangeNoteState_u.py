"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedChangeNoteState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeNoteState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeNoteState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeNoteState
    target = NoteTarget()
    mothers = (NoteStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "noteStateError",
        "event": "failed change note state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change note state error",
        "classDescription": "class contained all basic information/functinality of a failed change note state error"
    }
