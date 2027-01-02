"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteCreated
    target = NoteTarget()
    mothers = (NoteLifeCycleEvent,)
    defaultValues = {
        "eventType": "noteLifeCycleEvent",
        "event": "note created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note created event",
        "classDescription": "class contained all basic information/functinality of a note created event"
    }
