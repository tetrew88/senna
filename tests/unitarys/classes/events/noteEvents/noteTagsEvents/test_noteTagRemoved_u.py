"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteTagsEvents.noteTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteTagRemoved
    target = NoteTarget()
    mothers = (NoteTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "noteTagsEvent",
        "event": "note tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note tag removed event",
        "classDescription": "class contained all basic information/functinality of a note tag removed event"
    }
