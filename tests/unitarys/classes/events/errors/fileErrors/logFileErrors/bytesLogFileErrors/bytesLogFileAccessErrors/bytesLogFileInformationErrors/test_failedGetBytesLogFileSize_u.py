"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileSize import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesLogFileSize_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesLogFileSize

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesLogFileSize
    target = BytesLogFileTarget()
    mothers = (FailedGetBytesFileSize, FailedGetLogFileSize, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesLogFileInformationError",
        "event": "failed get bytes log file size",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes log file size error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes log file size error"
    }
