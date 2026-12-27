"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonFileName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonFileName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonFileName
    target = JsonFileTarget()
    mothers = (FailedGetFileName, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "failed get json file name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json file name error",
        "classDescription": "class contained all basic information/functinality of a failed get json file name error"
    }
