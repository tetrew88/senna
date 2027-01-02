"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteStorageEvent
    target = NoteTarget()
    mothers = (ClassStorageEvent, NoteEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "noteStorageEvent",
        "event": "note storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note storage event",
        "classDescription": "class contained all basic information/functinality of a note storage event"
    }
