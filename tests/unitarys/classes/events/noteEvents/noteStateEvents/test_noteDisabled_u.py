"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteDisabled
    target = NoteTarget()
    mothers = (NoteStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "noteStateEvent",
        "event": "note disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note disabled event",
        "classDescription": "class contained all basic information/functinality of a note disabled event"
    }
