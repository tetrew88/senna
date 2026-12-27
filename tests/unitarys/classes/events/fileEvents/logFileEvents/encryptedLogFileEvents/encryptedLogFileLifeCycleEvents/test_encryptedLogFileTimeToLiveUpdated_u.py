"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileTimeToLiveUpdated
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileTimeToLiveUpdated, LogFileTimeToLiveUpdated, EncryptedLogFileLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "encryptedLogFileLifeCycleEvent",
        "event": "encrypted log file time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file time to live updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file time to live updated event"
    }
