"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileDirectory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetConfigFileDirectory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetConfigFileDirectory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetConfigFileDirectory
    target = ConfigFileTarget()
    mothers = (FailedGetFileDirectory, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "configFileInformationError",
        "event": "failed get config file directory",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get config file directory error",
        "classDescription": "class contained all basic information/functinality of a failed get config file directory error"
    }
