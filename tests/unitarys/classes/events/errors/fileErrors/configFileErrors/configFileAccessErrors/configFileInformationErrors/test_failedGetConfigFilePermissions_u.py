"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFilePermissions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetConfigFilePermissions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetConfigFilePermissions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetConfigFilePermissions
    target = ConfigFileTarget()
    mothers = (FailedGetFilePermissions, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "configFileInformationError",
        "event": "failed get config file permissions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get config file permissions error",
        "classDescription": "class contained all basic information/functinality of a failed get config file permissions error"
    }
