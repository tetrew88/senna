"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesLogFileName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesLogFileName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesLogFileName
    target = BytesLogFileTarget()
    mothers = (FailedGetBytesFileName, FailedGetLogFileName, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesLogFileInformationError",
        "event": "failed get bytes log file name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes log file name error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes log file name error"
    }
