"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileDirectory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesLogFileDirectory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesLogFileDirectory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesLogFileDirectory
    target = BytesLogFileTarget()
    mothers = (FailedGetBytesFileDirectory, FailedGetLogFileDirectory, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesLogFileInformationError",
        "event": "failed get bytes log file directory",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes log file directory error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes log file directory error"
    }
