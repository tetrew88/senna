"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetConfigFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetConfigFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetConfigFilePath
    target = ConfigFileTarget()
    mothers = (FailedGetFilePath, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "configFileInformationError",
        "event": "failed get config file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get config file path error",
        "classDescription": "class contained all basic information/functinality of a failed get config file path error"
    }
