"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileModificationDenied
    target = EncryptedFileTarget()
    mothers = (FileModificationDenied, EncryptedFileStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "encryptedFileStateEvent",
        "event": "encrypted file modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of encrypted file modification denied event",
        "classDescription": "class contained all basic information/functinality of an encrypted file modification denied event"
    }
