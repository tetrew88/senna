"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileBaseName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetConfigFileBaseName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetConfigFileBaseName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetConfigFileBaseName
    target = ConfigFileTarget()
    mothers = (FailedGetFileBaseName, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "configFileInformationError",
        "event": "failed get config file base name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get config file base name error",
        "classDescription": "class contained all basic information/functinality of a failed get config file base name error"
    }
