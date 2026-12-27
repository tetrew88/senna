"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.failedCheckConfigFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckConfigFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckConfigFileChecksum
    target = ConfigFileTarget()
    mothers = (FailedCheckFileChecksum, ConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "configFileAccessError",
        "event": "failed check config file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check config file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check config file checksum error"
    }
