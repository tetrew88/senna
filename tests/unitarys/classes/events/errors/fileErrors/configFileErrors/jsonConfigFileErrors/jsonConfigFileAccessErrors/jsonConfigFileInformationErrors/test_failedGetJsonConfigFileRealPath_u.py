"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileRealPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonConfigFileRealPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileRealPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonConfigFileRealPath
    target = JsonConfigFileTarget()
    mothers = (FailedGetJsonFileRealPath, FailedGetConfigFileRealPath, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed get json config file real path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json config file real path error",
        "classDescription": "class contained all basic information/functinality of a failed get json config file real path error"
    }
