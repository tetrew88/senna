"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileWritability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesLogFileWritability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileWritability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesLogFileWritability
    target = BytesLogFileTarget()
    mothers = (FailedCheckBytesFileWritability, FailedCheckLogFileWritability, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesLogFileInformationError",
        "event": "failed check bytes log file writability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes log file writability error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes log file writability error"
    }
