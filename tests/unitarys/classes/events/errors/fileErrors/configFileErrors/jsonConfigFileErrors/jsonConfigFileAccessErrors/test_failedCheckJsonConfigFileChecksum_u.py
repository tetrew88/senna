"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.failedCheckJsonConfigFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonConfigFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonConfigFileChecksum
    target = JsonConfigFileTarget()
    mothers = (FailedCheckJsonFileChecksum, FailedCheckConfigFileChecksum, JsonConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "jsonConfigFileAccessError",
        "event": "failed check json config file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json config file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check json config file checksum error"
    }
