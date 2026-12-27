"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileRealPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonFileRealPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonFileRealPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonFileRealPath
    target = JsonFileTarget()
    mothers = (FailedGetFileRealPath, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "failed get json file real path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json file real path error",
        "classDescription": "class contained all basic information/functinality of a failed get json file real path error"
    }
