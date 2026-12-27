"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.failedComputeLogFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedComputeLogFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedComputeLogFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedComputeLogFileChecksum
    target = LogFileTarget()
    mothers = (FailedComputeFileChecksum, LogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "logFileAccessError",
        "event": "failed compute log file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed compute log file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed compute log file checksum error"
    }
