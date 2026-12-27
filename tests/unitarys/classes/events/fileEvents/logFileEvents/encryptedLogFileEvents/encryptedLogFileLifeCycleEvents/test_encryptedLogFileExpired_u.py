"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileExpired
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileExpired, LogFileExpired, EncryptedLogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "encryptedLogFileLifeCycleEvent",
        "event": "encrypted log file expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file expired event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file expired event"
    }
