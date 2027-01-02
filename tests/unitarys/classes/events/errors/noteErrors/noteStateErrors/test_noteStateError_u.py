"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteStateError
    target = NoteTarget()
    mothers = (ClassStateError, NoteError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "noteStateError",
        "event": "note state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note state error",
        "classDescription": "class contained all basic information/functinality of all note state error of the core"
    }
