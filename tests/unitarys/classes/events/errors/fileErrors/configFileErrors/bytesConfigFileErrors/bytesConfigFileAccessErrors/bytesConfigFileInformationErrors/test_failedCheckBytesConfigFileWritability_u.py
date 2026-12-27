"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileWritability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesConfigFileWritability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileWritability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesConfigFileWritability
    target = BytesConfigFileTarget()
    mothers = (FailedCheckBytesFileWritability, FailedCheckConfigFileWritability, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed check bytes config file writability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes config file writability error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes config file writability error"
    }
