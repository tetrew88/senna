"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileSize import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetConfigFileSize_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetConfigFileSize

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetConfigFileSize
    target = ConfigFileTarget()
    mothers = (FailedGetFileSize, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "configFileInformationError",
        "event": "failed get config file size",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get config file size error",
        "classDescription": "class contained all basic information/functinality of a failed get config file size error"
    }
