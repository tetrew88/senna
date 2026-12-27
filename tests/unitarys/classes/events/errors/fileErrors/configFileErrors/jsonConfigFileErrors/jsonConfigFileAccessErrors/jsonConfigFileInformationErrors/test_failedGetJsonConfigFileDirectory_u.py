"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileDirectory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonConfigFileDirectory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileDirectory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonConfigFileDirectory
    target = JsonConfigFileTarget()
    mothers = (FailedGetJsonFileDirectory, FailedGetConfigFileDirectory, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed get json config file directory",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json config file directory error",
        "classDescription": "class contained all basic information/functinality of a failed get json config file directory error"
    }
