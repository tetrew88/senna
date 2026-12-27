"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileDirectory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonFileDirectory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonFileDirectory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonFileDirectory
    target = JsonFileTarget()
    mothers = (FailedGetFileDirectory, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "failed get json file directory",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json file directory error",
        "classDescription": "class contained all basic information/functinality of a failed get json file directory error"
    }
