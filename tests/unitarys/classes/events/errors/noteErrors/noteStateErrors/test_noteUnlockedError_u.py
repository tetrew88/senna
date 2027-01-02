"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteUnlockedError
    target = NoteTarget()
    mothers = (NoteStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "noteStateError",
        "event": "note unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of note unlocked error",
        "classDescription": "class contained all basic information/functinality of a note unlocked error"
    }
