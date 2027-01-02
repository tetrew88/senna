"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.failedLoadNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadNote
    target = NoteTarget()
    mothers = (NoteStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "noteStorageError",
        "event": "failed load note",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load note error",
        "classDescription": "class contained all basic information/functinality of a failed load note error"
    }
