"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileComparisonEvents.encryptedLogFileDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedLogFileDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = EncryptedLogFileDiffChecked
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileDiffChecked, LogFileDiffChecked, EncryptedLogFileComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedLogFileComparisonEvent",
        "event": "encrypted log file diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file diff checked event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file diff checked event"
    }
