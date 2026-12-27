"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileSerializationErrors.failedSerializeBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedSerializeBytesFile, FailedSerializeConfigFile, BytesConfigFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesConfigFileSerializationError",
        "event": "failed serialize bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed serialize bytes config file error"
    }
