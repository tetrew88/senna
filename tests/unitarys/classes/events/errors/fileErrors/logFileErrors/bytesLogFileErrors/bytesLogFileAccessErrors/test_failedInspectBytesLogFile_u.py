"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.failedInspectBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedInspectBytesFile, FailedInspectLogFile, BytesLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "bytesLogFileAccessError",
        "event": "failed inspect bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed inspect bytes log file error"
    }
