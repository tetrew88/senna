"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteTagsEvents.noteTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteTagsUpdated
    target = NoteTarget()
    mothers = (NoteTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "noteTagsEvent",
        "event": "note tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note tags updated event",
        "classDescription": "class contained all basic information/functinality of a note tags updated event"
    }
