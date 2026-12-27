"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileManipulationErrors.jsonFileManipulationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileManipulationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileManipulationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileManipulationError
    target = JsonFileTarget()
    mothers = (FileManipulationError, JsonFileOperationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "jsonFileManipulationError",
        "event": "json file manipulation error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json file manipulation error",
        "classDescription": "class contained all basic information/functinality of all json file manipulation error of the core"
    }
