"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedActivateNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateNote
    target = NoteTarget()
    mothers = (NoteStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "noteStateError",
        "event": "failed activate note",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate note error",
        "classDescription": "class contained all basic information/functinality of a failed activate note error"
    }
