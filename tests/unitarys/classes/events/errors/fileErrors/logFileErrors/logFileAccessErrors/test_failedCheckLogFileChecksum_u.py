"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.failedCheckLogFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckLogFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckLogFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckLogFileChecksum
    target = LogFileTarget()
    mothers = (FailedCheckFileChecksum, LogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "logFileAccessError",
        "event": "failed check log file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check log file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check log file checksum error"
    }
