"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.invalidBytesFileChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidBytesFileChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidBytesFileChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidBytesFileChecksum
    target = BytesFileTarget()
    mothers = (InvalidFileChecksum, BytesFileAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "bytesFileAccessError",
        "event": "invalid bytes file checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid bytes file checksum error",
        "classDescription": "class contained all basic information/functinality of a invalid bytes file checksum error"
    }
