"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteTagsEvents.noteTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteTagsEvent
    target = NoteTarget()
    mothers = (ClassTagsEvent, NoteEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "noteTagsEvent",
        "event": "note tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note tags event",
        "classDescription": "class contained all basic information/functinality of a note tags event"
    }
