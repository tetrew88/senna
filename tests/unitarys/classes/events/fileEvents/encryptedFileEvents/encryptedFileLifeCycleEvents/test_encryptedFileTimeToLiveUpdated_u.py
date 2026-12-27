"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileTimeToLiveUpdated
    target = EncryptedFileTarget()
    mothers = (FileTimeToLiveUpdated, EncryptedFileLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "encryptedFileLifeCycleEvent",
        "event": "encrypted file time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file time to live updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted file time to live updated event"
    }
