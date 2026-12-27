"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileCompleteness import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesConfigFileCompleteness_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileCompleteness

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesConfigFileCompleteness
    target = BytesConfigFileTarget()
    mothers = (FailedCheckConfigFileCompleteness, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed check bytes config file completeness",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes config file completeness error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes config file completeness error"
    }
