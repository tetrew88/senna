"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileCreated
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileCreated, LogFileCreated, EncryptedLogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "encryptedLogFileLifeCycleEvent",
        "event": "encrypted log file created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file created event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file created event"
    }
