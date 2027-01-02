"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.failedUnregisterNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterNote
    target = NoteTarget()
    mothers = (NoteStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "noteStorageError",
        "event": "failed unregister note",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister note error",
        "classDescription": "class contained all basic information/functinality of a failed unregister note error"
    }
