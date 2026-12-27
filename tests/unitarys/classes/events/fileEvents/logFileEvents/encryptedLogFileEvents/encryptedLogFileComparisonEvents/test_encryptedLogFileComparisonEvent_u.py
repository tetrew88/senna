"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileComparisonEvents.encryptedLogFileComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedLogFileComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = EncryptedLogFileComparisonEvent
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileComparisonEvent, LogFileComparisonEvent, EncryptedLogFileEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedLogFileComparisonEvent",
        "event": "encrypted log file comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file comparison event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file comparison event"
    }
