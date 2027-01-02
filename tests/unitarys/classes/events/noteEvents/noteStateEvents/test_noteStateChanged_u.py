"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteStateChanged
    target = NoteTarget()
    mothers = (NoteStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "noteStateEvent",
        "event": "note state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note state changed event",
        "classDescription": "class contained all basic information/functinality of a note state changed event"
    }
