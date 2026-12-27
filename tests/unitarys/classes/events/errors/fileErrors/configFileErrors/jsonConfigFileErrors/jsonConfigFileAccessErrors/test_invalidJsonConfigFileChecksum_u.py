"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.invalidJsonConfigFileChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidJsonConfigFileChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidJsonConfigFileChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidJsonConfigFileChecksum
    target = JsonConfigFileTarget()
    mothers = (InvalidJsonFileChecksum, InvalidConfigFileChecksum, JsonConfigFileAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "jsonConfigFileAccessError",
        "event": "invalid json config file checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid json config file checksum error",
        "classDescription": "class contained all basic information/functinality of a invalid json config file checksum error"
    }
