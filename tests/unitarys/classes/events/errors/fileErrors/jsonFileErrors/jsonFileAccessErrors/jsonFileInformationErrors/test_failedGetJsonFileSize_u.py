"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileSize import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonFileSize_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonFileSize

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonFileSize
    target = JsonFileTarget()
    mothers = (FailedGetFileSize, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "failed get json file size",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json file size error",
        "classDescription": "class contained all basic information/functinality of a failed get json file size error"
    }
