"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.notePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_notePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotePriorityChanged
    target = NoteTarget()
    mothers = (NoteStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "noteStateEvent",
        "event": "note priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note priority changed event",
        "classDescription": "class contained all basic information/functinality of a note priority changed event"
    }
