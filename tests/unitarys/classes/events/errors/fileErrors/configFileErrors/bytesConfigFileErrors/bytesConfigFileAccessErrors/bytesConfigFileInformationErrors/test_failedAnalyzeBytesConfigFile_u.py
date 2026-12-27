"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedAnalyzeBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAnalyzeBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAnalyzeBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAnalyzeBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedAnalyzeBytesFile, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed analyze bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed analyze bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed analyze bytes config file error"
    }
