"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.invalidLogFileChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidLogFileChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidLogFileChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidLogFileChecksum
    target = LogFileTarget()
    mothers = (InvalidFileChecksum, LogFileAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "logFileAccessError",
        "event": "invalid log file checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid log file checksum error",
        "classDescription": "class contained all basic information/functinality of a invalid log file checksum error"
    }
