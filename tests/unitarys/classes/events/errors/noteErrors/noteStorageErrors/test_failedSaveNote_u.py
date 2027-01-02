"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.failedSaveNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveNote
    target = NoteTarget()
    mothers = (NoteStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "noteStorageError",
        "event": "failed save note",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save note error",
        "classDescription": "class contained all basic information/functinality of a failed save note error"
    }
