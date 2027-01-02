"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteStateEvent
    target = NoteTarget()
    mothers = (ClassStateEvent, NoteEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "noteStateEvent",
        "event": "note state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note state event",
        "classDescription": "class contained all basic information/functinality of a note state event"
    }
