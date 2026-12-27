"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.jsonFileExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileExpiredError
    target = JsonFileTarget()
    mothers = (FileExpiredError, JsonFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonFileLifeCycleError",
        "event": "json file expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of json file expired error",
        "classDescription": "class contained all basic information/functinality of a json file expired error"
    }
