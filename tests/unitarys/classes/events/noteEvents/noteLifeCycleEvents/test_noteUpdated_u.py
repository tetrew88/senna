"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteUpdated
    target = NoteTarget()
    mothers = (NoteLifeCycleEvent,)
    defaultValues = {
        "eventType": "noteLifeCycleEvent",
        "event": "note updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note updated event",
        "classDescription": "class contained all basic information/functinality of a note updated event"
    }
