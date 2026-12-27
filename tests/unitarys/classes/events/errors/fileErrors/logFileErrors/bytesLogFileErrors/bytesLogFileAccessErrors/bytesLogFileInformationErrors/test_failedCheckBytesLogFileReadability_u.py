"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileReadability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesLogFileReadability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileReadability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesLogFileReadability
    target = BytesLogFileTarget()
    mothers = (FailedCheckBytesFileReadability, FailedCheckLogFileReadability, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesLogFileInformationError",
        "event": "failed check bytes log file readability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes log file readability error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes log file readability error"
    }
