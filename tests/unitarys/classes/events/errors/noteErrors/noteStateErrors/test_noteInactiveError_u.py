"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteInactiveError
    target = NoteTarget()
    mothers = (NoteStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "noteStateError",
        "event": "note inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of note inactive error",
        "classDescription": "class contained all basic information/functinality of a note inactive error"
    }
