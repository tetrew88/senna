"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonConfigFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonConfigFilePath
    target = JsonConfigFileTarget()
    mothers = (FailedGetJsonFilePath, FailedGetConfigFilePath, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed get json config file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json config file path error",
        "classDescription": "class contained all basic information/functinality of a failed get json config file path error"
    }
