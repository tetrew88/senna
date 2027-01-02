"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedUnlockNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockNote
    target = NoteTarget()
    mothers = (NoteStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "noteStateError",
        "event": "failed unlock note",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock note error",
        "classDescription": "class contained all basic information/functinality of a failed unlock note error"
    }
