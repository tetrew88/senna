"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFilePermissions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonConfigFilePermissions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFilePermissions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonConfigFilePermissions
    target = JsonConfigFileTarget()
    mothers = (FailedGetJsonFilePermissions, FailedGetConfigFilePermissions, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed get json config file permissions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json config file permissions error",
        "classDescription": "class contained all basic information/functinality of a failed get json config file permissions error"
    }
