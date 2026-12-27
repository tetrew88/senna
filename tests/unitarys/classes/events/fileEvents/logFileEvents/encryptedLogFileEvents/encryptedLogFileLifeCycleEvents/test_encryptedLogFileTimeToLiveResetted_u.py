"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileTimeToLiveResetted
    target = EncryptedLogFileTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (EncryptedFileTimeToLiveResetted, LogFileTimeToLiveResetted, EncryptedLogFileTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "encryptedLogFileLifeCycleEvent",
        "event": "encrypted log file time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file time to live resetted event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file time to live resetted event"
    }
