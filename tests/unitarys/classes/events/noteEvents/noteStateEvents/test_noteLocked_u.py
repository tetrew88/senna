"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteLocked
    target = NoteTarget()
    mothers = (NoteStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "noteStateEvent",
        "event": "note locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note locked event",
        "classDescription": "class contained all basic information/functinality of a note locked event"
    }
