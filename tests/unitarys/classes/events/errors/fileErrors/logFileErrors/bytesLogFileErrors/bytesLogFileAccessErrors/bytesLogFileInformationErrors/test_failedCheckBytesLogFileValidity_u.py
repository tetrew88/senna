"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileValidity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesLogFileValidity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileValidity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesLogFileValidity
    target = BytesLogFileTarget()
    mothers = (FailedCheckLogFileValidity, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesLogFileInformationError",
        "event": "failed check bytes log file validity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes log file validity error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes log file validity error"
    }
