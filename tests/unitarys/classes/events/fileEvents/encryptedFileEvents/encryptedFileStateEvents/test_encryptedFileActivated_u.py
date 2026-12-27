"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileActivated
    target = EncryptedFileTarget()
    mothers = (FileActivated, EncryptedFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedFileStateEvent",
        "event": "encrypted file activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file activated event",
        "classDescription": "class contained all basic information/functinality of an encrypted file activated event"
    }
