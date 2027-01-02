"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteTimeToLiveUpdated
    target = NoteTarget()
    mothers = (NoteLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "noteLifeCycleEvent",
        "event": "note time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note time to live updated event",
        "classDescription": "class contained all basic information/functinality of a note time to live updated event"
    }
