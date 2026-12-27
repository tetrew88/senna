"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFilePermissions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonFilePermissions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonFilePermissions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonFilePermissions
    target = JsonFileTarget()
    mothers = (FailedGetFilePermissions, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "failed get json file permissions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json file permissions error",
        "classDescription": "class contained all basic information/functinality of a failed get json file permissions error"
    }
