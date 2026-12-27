"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonFilePath
    target = JsonFileTarget()
    mothers = (FailedGetFilePath, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "failed get json file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json file path error",
        "classDescription": "class contained all basic information/functinality of a failed get json file path error"
    }
