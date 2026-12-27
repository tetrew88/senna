"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.invalidConfigFileChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidConfigFileChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidConfigFileChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidConfigFileChecksum
    target = ConfigFileTarget()
    mothers = (InvalidFileChecksum, ConfigFileAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "configFileAccessError",
        "event": "invalid config file checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid config file checksum error",
        "classDescription": "class contained all basic information/functinality of a invalid config file checksum error"
    }
