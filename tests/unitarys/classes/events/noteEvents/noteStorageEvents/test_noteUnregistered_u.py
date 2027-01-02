"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteUnregistered
    target = NoteTarget()
    mothers = (NoteStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "noteStorageEvent",
        "event": "note unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note unregistered event",
        "classDescription": "class contained all basic information/functinality of a note unregistered event"
    }
