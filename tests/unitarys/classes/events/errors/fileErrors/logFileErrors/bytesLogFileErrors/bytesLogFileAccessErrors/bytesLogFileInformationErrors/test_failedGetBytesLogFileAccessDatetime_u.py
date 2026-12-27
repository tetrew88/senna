"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileAccessDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesLogFileAccessDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesLogFileAccessDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesLogFileAccessDatetime
    target = BytesLogFileTarget()
    mothers = (FailedGetBytesFileAccessDatetime, FailedGetLogFileAccessDatetime, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesLogFileInformationError",
        "event": "failed get bytes log file access datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes log file access datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes log file access datetime error"
    }
