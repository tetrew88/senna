"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileCreationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonFileCreationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonFileCreationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonFileCreationDatetime
    target = JsonFileTarget()
    mothers = (FailedGetFileCreationDatetime, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "failed get json file creation datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json file creation datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get json file creation datetime error"
    }
