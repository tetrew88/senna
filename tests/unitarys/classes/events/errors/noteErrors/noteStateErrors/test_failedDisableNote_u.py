"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedDisableNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableNote
    target = NoteTarget()
    mothers = (NoteStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "noteStateError",
        "event": "failed disable note",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable note error",
        "classDescription": "class contained all basic information/functinality of a failed disable note error"
    }
