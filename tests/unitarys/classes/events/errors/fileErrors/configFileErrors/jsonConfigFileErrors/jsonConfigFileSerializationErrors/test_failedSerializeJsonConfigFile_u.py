"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileSerializationErrors.failedSerializeJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedSerializeJsonFile, FailedSerializeConfigFile, JsonConfigFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonConfigFileSerializationError",
        "event": "failed serialize json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize json config file error",
        "classDescription": "class contained all basic information/functinality of a failed serialize json config file error"
    }
