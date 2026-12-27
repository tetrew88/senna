"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileAccessDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonFileAccessDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonFileAccessDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonFileAccessDatetime
    target = JsonFileTarget()
    mothers = (FailedGetFileAccessDatetime, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "failed get json file access datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json file access datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get json file access datetime error"
    }
