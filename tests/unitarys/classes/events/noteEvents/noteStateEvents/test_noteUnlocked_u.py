"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteUnlocked
    target = NoteTarget()
    mothers = (NoteStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "noteStateEvent",
        "event": "note unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note unlocked event",
        "classDescription": "class contained all basic information/functinality of a note unlocked event"
    }
