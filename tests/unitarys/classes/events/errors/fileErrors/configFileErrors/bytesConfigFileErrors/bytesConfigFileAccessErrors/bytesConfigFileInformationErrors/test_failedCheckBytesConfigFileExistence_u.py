"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileExistence import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesConfigFileExistence_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileExistence

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesConfigFileExistence
    target = BytesConfigFileTarget()
    mothers = (FailedCheckBytesFileExistence, FailedCheckConfigFileExistence, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed check bytes config file existence",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes config file existence error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes config file existence error"
    }
