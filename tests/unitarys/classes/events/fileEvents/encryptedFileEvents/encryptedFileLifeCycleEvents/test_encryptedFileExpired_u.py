"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileExpired
    target = EncryptedFileTarget()
    mothers = (FileExpired, EncryptedFileLifeCycleEvent)
    defaultValues = {
        "eventType": "encryptedFileLifeCycleEvent",
        "event": "encrypted file expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file expired event",
        "classDescription": "class contained all basic information/functinality of an encrypted file expired event"
    }
