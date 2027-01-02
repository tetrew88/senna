"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteConformityChecked
    target = NoteTarget()
    mothers = (NoteStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "noteStateEvent",
        "event": "note conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note conformity checked event",
        "classDescription": "class contained all basic information/functinality of a note conformity checked event"
    }
