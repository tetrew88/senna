"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.failedComputeBytesLogFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedComputeBytesLogFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedComputeBytesLogFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedComputeBytesLogFileChecksum
    target = BytesLogFileTarget()
    mothers = (FailedComputeBytesFileChecksum, FailedComputeLogFileChecksum, BytesLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "bytesLogFileAccessError",
        "event": "failed compute bytes log file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed compute bytes log file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed compute bytes log file checksum error"
    }
