"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileSerializationErrors.failedDeserializeBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedDeserializeBytesFile, FailedDeserializeConfigFile, BytesConfigFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesConfigFileSerializationError",
        "event": "failed deserialize bytes config file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize bytes config file error"
    }
