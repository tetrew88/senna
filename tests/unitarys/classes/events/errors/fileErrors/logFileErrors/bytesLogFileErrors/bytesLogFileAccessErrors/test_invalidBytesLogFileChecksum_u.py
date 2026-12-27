"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.invalidBytesLogFileChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidBytesLogFileChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidBytesLogFileChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidBytesLogFileChecksum
    target = BytesLogFileTarget()
    mothers = (InvalidBytesFileChecksum, InvalidLogFileChecksum, BytesLogFileAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "bytesLogFileAccessError",
        "event": "invalid bytes log file checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid bytes log file checksum error",
        "classDescription": "class contained all basic information/functinality of a invalid bytes log file checksum error"
    }
