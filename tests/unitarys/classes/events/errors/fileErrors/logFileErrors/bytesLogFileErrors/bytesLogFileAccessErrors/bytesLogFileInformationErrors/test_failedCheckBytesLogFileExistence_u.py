"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileExistence import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesLogFileExistence_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileExistence

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesLogFileExistence
    target = BytesLogFileTarget()
    mothers = (FailedCheckBytesFileExistence, FailedCheckLogFileExistence, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesLogFileInformationError",
        "event": "failed check bytes log file existence",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes log file existence error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes log file existence error"
    }
