"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteSaved
    target = NoteTarget()
    mothers = (NoteStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "noteStorageEvent",
        "event": "note saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note saved event",
        "classDescription": "class contained all basic information/functinality of a note saved event"
    }
