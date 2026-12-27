"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesConfigFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesConfigFilePath
    target = BytesConfigFileTarget()
    mothers = (FailedGetBytesFilePath, FailedGetConfigFilePath, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed get bytes config file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes config file path error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes config file path error"
    }
