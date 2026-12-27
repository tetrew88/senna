"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFilePermissions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesLogFilePermissions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesLogFilePermissions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesLogFilePermissions
    target = BytesLogFileTarget()
    mothers = (FailedGetBytesFilePermissions, FailedGetLogFilePermissions, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesLogFileInformationError",
        "event": "failed get bytes log file permissions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes log file permissions error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes log file permissions error"
    }
