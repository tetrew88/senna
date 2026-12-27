"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.failedComputeJsonLogFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedComputeJsonLogFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedComputeJsonLogFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedComputeJsonLogFileChecksum
    target = JsonLogFileTarget()
    mothers = (FailedComputeJsonFileChecksum, FailedComputeLogFileChecksum, JsonLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "jsonLogFileAccessError",
        "event": "failed compute json log file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed compute json log file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed compute json log file checksum error"
    }
