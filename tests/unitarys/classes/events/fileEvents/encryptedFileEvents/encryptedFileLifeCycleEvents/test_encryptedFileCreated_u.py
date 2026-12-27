"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileCreated
    target = EncryptedFileTarget()
    mothers = (FileCreated, EncryptedFileLifeCycleEvent)
    defaultValues = {
        "eventType": "encryptedFileLifeCycleEvent",
        "event": "encrypted file created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file created event",
        "classDescription": "class contained all basic information/functinality of an encrypted file created event"
    }
