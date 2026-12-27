"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.failedCheckJsonLogFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonLogFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonLogFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonLogFileChecksum
    target = JsonLogFileTarget()
    mothers = (FailedCheckJsonFileChecksum, FailedCheckLogFileChecksum, JsonLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "jsonLogFileAccessError",
        "event": "failed check json log file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json log file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check json log file checksum error"
    }
