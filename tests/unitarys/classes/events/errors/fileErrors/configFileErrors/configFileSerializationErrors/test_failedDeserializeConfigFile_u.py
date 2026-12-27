"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileSerializationErrors.failedDeserializeConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeConfigFile
    target = ConfigFileTarget()
    mothers = (FailedDeserializeFile, ConfigFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "configFileSerializationError",
        "event": "failed deserialize config file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize config file error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize config file error"
    }
