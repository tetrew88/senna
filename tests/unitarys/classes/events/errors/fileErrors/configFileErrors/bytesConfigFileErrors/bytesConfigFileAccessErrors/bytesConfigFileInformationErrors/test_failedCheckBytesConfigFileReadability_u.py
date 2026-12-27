"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileReadability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesConfigFileReadability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileReadability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesConfigFileReadability
    target = BytesConfigFileTarget()
    mothers = (FailedCheckBytesFileReadability, FailedCheckConfigFileReadability, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed check bytes config file readability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes config file readability error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes config file readability error"
    }
