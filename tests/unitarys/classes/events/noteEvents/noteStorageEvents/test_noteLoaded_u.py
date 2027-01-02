"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteLoaded
    target = NoteTarget()
    mothers = (NoteStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "noteStorageEvent",
        "event": "note loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note loaded event",
        "classDescription": "class contained all basic information/functinality of a note loaded event"
    }
