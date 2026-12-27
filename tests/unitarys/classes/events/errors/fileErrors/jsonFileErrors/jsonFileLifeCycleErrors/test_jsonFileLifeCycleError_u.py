"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.jsonFileLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileLifeCycleError
    target = JsonFileTarget()
    mothers = (FileLifeCycleError, JsonFileError)
    defaultValues = {
        "eventType": "jsonFileLifeCycleError",
        "event": "json file life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json file life cycle error",
        "classDescription": "class contained all basic information/functinality of all json file life cycle error of the core"
    }
