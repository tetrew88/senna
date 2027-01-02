"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.noteStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteStorageError
    target = NoteTarget()
    mothers = (ClassStorageError, NoteError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "noteStorageError",
        "event": "note storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of note storage error",
        "classDescription": "class contained all basic information/functinality of all note storage error of the core"
    }
