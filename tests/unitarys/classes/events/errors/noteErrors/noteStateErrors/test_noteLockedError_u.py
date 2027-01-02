"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteLockedError
    target = NoteTarget()
    mothers = (NoteStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "noteStateError",
        "event": "note locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of note locked error",
        "classDescription": "class contained all basic information/functinality of a note locked error"
    }
