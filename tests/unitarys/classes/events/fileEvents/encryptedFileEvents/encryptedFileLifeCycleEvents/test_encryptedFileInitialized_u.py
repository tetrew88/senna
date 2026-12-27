"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileInitialized
    target = EncryptedFileTarget()
    mothers = (FileInitialized, EncryptedFileLifeCycleEvent)
    defaultValues = {
        "eventType": "encryptedFileLifeCycleEvent",
        "event": "encrypted file initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file initialized event",
        "classDescription": "class contained all basic information/functinality of an encrypted file initialized event"
    }
