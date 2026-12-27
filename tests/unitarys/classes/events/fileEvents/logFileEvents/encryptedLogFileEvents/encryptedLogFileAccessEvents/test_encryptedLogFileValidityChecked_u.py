"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileValidityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileValidityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileValidityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileValidityChecked
    target = EncryptedLogFileTarget()
    mothers = (LogFileValidityChecked, EncryptedLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedLogFileAccessEvent",
        "event": "encrypted log file validity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file validity checked event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file validity checked event"
    }
