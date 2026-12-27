"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileDisabled
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileDisabled, LogFileDisabled, EncryptedLogFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedLogFileStateEvent",
        "event": "encrypted log file disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file disabled event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file disabled event"
    }
