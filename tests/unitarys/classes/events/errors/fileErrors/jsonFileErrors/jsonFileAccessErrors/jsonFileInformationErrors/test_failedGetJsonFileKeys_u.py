"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileKeys import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonFileKeys_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonFileKeys

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonFileKeys
    target = JsonFileTarget()
    mothers = (JsonFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "failed get json file keys",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json file keys error",
        "classDescription": "class contained all basic information/functinality of a failed get json file keys error"
    }
