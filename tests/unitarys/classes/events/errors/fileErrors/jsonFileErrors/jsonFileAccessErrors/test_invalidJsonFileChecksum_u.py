"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.invalidJsonFileChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidJsonFileChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidJsonFileChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidJsonFileChecksum
    target = JsonFileTarget()
    mothers = (InvalidFileChecksum, JsonFileAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "jsonFileAccessError",
        "event": "invalid json file checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid json file checksum error",
        "classDescription": "class contained all basic information/functinality of a invalid json file checksum error"
    }
