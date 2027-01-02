"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteModificationDenied
    target = NoteTarget()
    mothers = (NoteStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "noteStateEvent",
        "event": "note modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of note modification denied event",
        "classDescription": "class contained all basic information/functinality of a note modification denied event"
    }
