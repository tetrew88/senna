"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedLockNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockNote
    target = NoteTarget()
    mothers = (NoteStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "noteStateError",
        "event": "failed lock note",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock note error",
        "classDescription": "class contained all basic information/functinality of a failed lock note error"
    }
