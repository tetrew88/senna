"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.invalidBytesConfigFileChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidBytesConfigFileChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidBytesConfigFileChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidBytesConfigFileChecksum
    target = BytesConfigFileTarget()
    mothers = (InvalidBytesFileChecksum, InvalidConfigFileChecksum, BytesConfigFileAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "bytesConfigFileAccessError",
        "event": "invalid bytes config file checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid bytes config file checksum error",
        "classDescription": "class contained all basic information/functinality of a invalid bytes config file checksum error"
    }
