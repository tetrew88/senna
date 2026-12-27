"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileSerializationErrors.failedSerializeConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeConfigFile
    target = ConfigFileTarget()
    mothers = (FailedSerializeFile, ConfigFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "configFileSerializationError",
        "event": "failed serialize config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize config file error",
        "classDescription": "class contained all basic information/functinality of a failed serialize config file error"
    }
