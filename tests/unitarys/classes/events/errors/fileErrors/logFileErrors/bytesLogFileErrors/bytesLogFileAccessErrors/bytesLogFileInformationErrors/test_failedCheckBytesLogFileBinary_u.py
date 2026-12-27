"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileBinary import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesLogFileBinary_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileBinary

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesLogFileBinary
    target = BytesLogFileTarget()
    mothers = (FailedCheckBytesFileBinary, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesLogFileInformationError",
        "event": "failed check bytes log file binary",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes log file binary error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes log file binary error"
    }
