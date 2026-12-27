"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileSerializationErrors.configFileSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileSerializationError
    target = ConfigFileTarget()
    mothers = (FileSerializationError, ConfigFileError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "configFileSerializationError",
        "event": "config file serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of config file serialization error",
        "classDescription": "class contained all basic information/functinality of all config file serialization error of the core"
    }
