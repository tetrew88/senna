"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileSerializationErrors.failedDeserializeJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedDeserializeJsonFile, FailedDeserializeConfigFile, JsonConfigFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonConfigFileSerializationError",
        "event": "failed deserialize json config file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize json config file error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize json config file error"
    }
