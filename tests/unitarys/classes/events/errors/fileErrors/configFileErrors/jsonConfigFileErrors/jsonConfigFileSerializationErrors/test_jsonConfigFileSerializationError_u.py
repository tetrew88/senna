"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileSerializationErrors.jsonConfigFileSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileSerializationError
    target = JsonConfigFileTarget()
    mothers = (JsonFileSerializationError, ConfigFileSerializationError, JsonConfigFileError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonConfigFileSerializationError",
        "event": "json config file serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json config file serialization error",
        "classDescription": "class contained all basic information/functinality of all json config file serialization error of the core"
    }
