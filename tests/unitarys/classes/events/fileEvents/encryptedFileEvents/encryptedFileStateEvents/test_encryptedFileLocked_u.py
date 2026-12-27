"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileLocked
    target = EncryptedFileTarget()
    mothers = (FileLocked, EncryptedFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedFileStateEvent",
        "event": "encrypted file locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file locked event",
        "classDescription": "class contained all basic information/functinality of an encrypted file locked event"
    }
