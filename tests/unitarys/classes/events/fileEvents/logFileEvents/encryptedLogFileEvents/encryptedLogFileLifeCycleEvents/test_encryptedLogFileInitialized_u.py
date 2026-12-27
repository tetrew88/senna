"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileInitialized
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileInitialized, LogFileInitialized, EncryptedLogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "encryptedLogFileLifeCycleEvent",
        "event": "encrypted log file initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file initialized event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file initialized event"
    }
