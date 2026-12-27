"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileRealPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetConfigFileRealPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetConfigFileRealPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetConfigFileRealPath
    target = ConfigFileTarget()
    mothers = (FailedGetFileRealPath, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "configFileInformationError",
        "event": "failed get config file real path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get config file real path error",
        "classDescription": "class contained all basic information/functinality of a failed get config file real path error"
    }
