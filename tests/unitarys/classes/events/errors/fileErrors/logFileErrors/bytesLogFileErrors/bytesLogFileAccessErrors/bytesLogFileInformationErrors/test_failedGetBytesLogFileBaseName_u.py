"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileBaseName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesLogFileBaseName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesLogFileBaseName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesLogFileBaseName
    target = BytesLogFileTarget()
    mothers = (FailedGetBytesFileBaseName, FailedGetLogFileBaseName, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesLogFileInformationError",
        "event": "failed get bytes log file base name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes log file base name error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes log file base name error"
    }
