"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteActiveError
    target = NoteTarget()
    mothers = (NoteStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "noteStateError",
        "event": "note active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of note active error",
        "classDescription": "class contained all basic information/functinality of a note active error"
    }
