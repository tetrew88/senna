"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteActivated
    target = NoteTarget()
    mothers = (NoteStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "noteStateEvent",
        "event": "note activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note activated event",
        "classDescription": "class contained all basic information/functinality of a note activated event"
    }
