"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileInspected
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileInspected, LogFileInspected, EncryptedLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "encryptedLogFileAccessEvent",
        "event": "encrypted log file inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file inspected event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file inspected event"
    }
