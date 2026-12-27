"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileRealPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesLogFileRealPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesLogFileRealPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesLogFileRealPath
    target = BytesLogFileTarget()
    mothers = (FailedGetBytesFileRealPath, FailedGetLogFileRealPath, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesLogFileInformationError",
        "event": "failed get bytes log file real path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes log file real path error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes log file real path error"
    }
