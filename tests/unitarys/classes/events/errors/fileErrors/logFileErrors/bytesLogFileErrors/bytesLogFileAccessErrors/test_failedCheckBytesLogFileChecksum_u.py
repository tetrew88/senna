"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.failedCheckBytesLogFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesLogFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesLogFileChecksum
    target = BytesLogFileTarget()
    mothers = (FailedCheckBytesFileChecksum, FailedCheckLogFileChecksum, BytesLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "bytesLogFileAccessError",
        "event": "failed check bytes log file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes log file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes log file checksum error"
    }
