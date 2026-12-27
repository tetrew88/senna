"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileAnalyzed import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileAnalyzed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileAnalyzed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileAnalyzed
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileAnalyzed, LogFileAnalyzed, EncryptedLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "encryptedLogFileAccessEvent",
        "event": "encrypted log file analyzed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file analyzed event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file analyzed event"
    }
