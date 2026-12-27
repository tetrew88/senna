"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.failedComputeConfigFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedComputeConfigFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedComputeConfigFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedComputeConfigFileChecksum
    target = ConfigFileTarget()
    mothers = (FailedComputeFileChecksum, ConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "configFileAccessError",
        "event": "failed compute config file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed compute config file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed compute config file checksum error"
    }
