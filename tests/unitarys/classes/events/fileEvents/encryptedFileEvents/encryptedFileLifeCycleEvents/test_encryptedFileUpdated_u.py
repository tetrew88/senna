"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileUpdated
    target = EncryptedFileTarget()
    mothers = (FileUpdated, EncryptedFileLifeCycleEvent)
    defaultValues = {
        "eventType": "encryptedFileLifeCycleEvent",
        "event": "encrypted file updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted file updated event"
    }
