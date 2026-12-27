"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileDisabled
    target = EncryptedFileTarget()
    mothers = (FileDisabled, EncryptedFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedFileStateEvent",
        "event": "encrypted file disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file disabled event",
        "classDescription": "class contained all basic information/functinality of an encrypted file disabled event"
    }
