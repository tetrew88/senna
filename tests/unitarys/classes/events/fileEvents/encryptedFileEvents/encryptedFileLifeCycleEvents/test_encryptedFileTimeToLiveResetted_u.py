"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileTimeToLiveResetted
    target = EncryptedFileTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (FileTimeToLiveResetted, EncryptedFileTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "encryptedFileLifeCycleEvent",
        "event": "encrypted file time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file time to live resetted event",
        "classDescription": "class contained all basic information/functinality of an encrypted file time to live resetted event"
    }
