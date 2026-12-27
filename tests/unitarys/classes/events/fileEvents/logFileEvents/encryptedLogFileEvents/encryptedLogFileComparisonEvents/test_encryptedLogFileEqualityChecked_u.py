"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileComparisonEvents.encryptedLogFileEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedLogFileEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = EncryptedLogFileEqualityChecked
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileEqualityChecked, LogFileEqualityChecked, EncryptedLogFileComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedLogFileComparisonEvent",
        "event": "encrypted log file equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file equality checked event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file equality checked event"
    }
