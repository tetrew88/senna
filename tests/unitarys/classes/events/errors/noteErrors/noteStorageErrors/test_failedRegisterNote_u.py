"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.failedRegisterNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterNote
    target = NoteTarget()
    mothers = (NoteStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "noteStorageError",
        "event": "failed register note",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register note error",
        "classDescription": "class contained all basic information/functinality of a failed register note error"
    }
