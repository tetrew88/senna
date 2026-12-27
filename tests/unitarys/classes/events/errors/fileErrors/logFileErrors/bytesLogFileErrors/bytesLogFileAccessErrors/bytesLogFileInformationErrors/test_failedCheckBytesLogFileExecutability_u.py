"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileExecutability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesLogFileExecutability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileExecutability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesLogFileExecutability
    target = BytesLogFileTarget()
    mothers = (FailedCheckBytesFileExecutability, FailedCheckLogFileExecutability, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesLogFileInformationError",
        "event": "failed check bytes log file executability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes log file executability error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes log file executability error"
    }
