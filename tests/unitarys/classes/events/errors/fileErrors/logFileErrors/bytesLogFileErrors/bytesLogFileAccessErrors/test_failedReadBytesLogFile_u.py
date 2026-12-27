"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.failedReadBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedReadBytesFile, FailedReadLogFile, BytesLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesLogFileAccessError",
        "event": "failed read bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed read bytes log file error"
    }
