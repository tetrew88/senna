"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileCreationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesLogFileCreationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesLogFileCreationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesLogFileCreationDatetime
    target = BytesLogFileTarget()
    mothers = (FailedGetBytesFileCreationDatetime, FailedGetLogFileCreationDatetime, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesLogFileInformationError",
        "event": "failed get bytes log file creation datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes log file creation datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes log file creation datetime error"
    }
