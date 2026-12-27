"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileExecutability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesConfigFileExecutability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileExecutability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesConfigFileExecutability
    target = BytesConfigFileTarget()
    mothers = (FailedCheckBytesFileExecutability, FailedCheckConfigFileExecutability, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed check bytes config file executability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes config file executability error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes config file executability error"
    }
