"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.failedComputeJsonConfigFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedComputeJsonConfigFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedComputeJsonConfigFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedComputeJsonConfigFileChecksum
    target = JsonConfigFileTarget()
    mothers = (FailedComputeJsonFileChecksum, FailedComputeConfigFileChecksum, JsonConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "jsonConfigFileAccessError",
        "event": "failed compute json config file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed compute json config file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed compute json config file checksum error"
    }
