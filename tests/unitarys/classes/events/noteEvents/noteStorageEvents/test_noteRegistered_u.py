"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteRegistered
    target = NoteTarget()
    mothers = (NoteStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "noteStorageEvent",
        "event": "note registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note registered event",
        "classDescription": "class contained all basic information/functinality of a note registered event"
    }
