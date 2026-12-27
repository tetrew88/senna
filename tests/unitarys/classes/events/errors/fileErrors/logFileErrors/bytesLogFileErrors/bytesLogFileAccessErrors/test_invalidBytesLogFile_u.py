"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.invalidBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidBytesLogFile
    target = BytesLogFileTarget()
    mothers = (InvalidLogFile, BytesLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesLogFileAccessError",
        "event": "invalid bytes log file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid bytes log file error",
        "classDescription": "class contained all basic information/functinality of a invalid bytes log file error"
    }
