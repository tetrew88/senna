"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesLogFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesLogFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesLogFilePath
    target = BytesLogFileTarget()
    mothers = (FailedGetBytesFilePath, FailedGetLogFilePath, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesLogFileInformationError",
        "event": "failed get bytes log file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes log file path error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes log file path error"
    }
