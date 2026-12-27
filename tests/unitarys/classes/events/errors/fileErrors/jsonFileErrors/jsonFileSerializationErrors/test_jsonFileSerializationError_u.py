"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileSerializationErrors.jsonFileSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileSerializationError
    target = JsonFileTarget()
    mothers = (FileSerializationError, JsonFileError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonFileSerializationError",
        "event": "json file serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json file serialization error",
        "classDescription": "class contained all basic information/functinality of all json file serialization error of the core"
    }
