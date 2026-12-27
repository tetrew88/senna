"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileSerializationErrors.bytesConfigFileSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileSerializationError
    target = BytesConfigFileTarget()
    mothers = (BytesFileSerializationError, ConfigFileSerializationError, BytesConfigFileError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesConfigFileSerializationError",
        "event": "bytes config file serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes config file serialization error",
        "classDescription": "class contained all basic information/functinality of all bytes config file serialization error of the core"
    }
