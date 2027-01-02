"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.notePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotePriorityError
    target = NoteTarget()
    mothers = (NoteStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "noteStateError",
        "event": "note priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of note priority error",
        "classDescription": "class contained all basic information/functinality of a note priority error"
    }
