"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileValidity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesConfigFileValidity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileValidity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesConfigFileValidity
    target = BytesConfigFileTarget()
    mothers = (FailedCheckConfigFileValidity, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed check bytes config file validity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes config file validity error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes config file validity error"
    }
