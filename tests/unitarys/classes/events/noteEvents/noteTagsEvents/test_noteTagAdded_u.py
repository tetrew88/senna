"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteTagsEvents.noteTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteTagAdded
    target = NoteTarget()
    mothers = (NoteTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "noteTagsEvent",
        "event": "note tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note tag added event",
        "classDescription": "class contained all basic information/functinality of a note tag added event"
    }
