"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileError
    target = BytesConfigFileTarget()
    mothers = (BytesConfigFileEvent, BytesFileError, ConfigFileError)
    defaultValues = {
        "eventType": "bytesConfigFileError",
        "event": "bytes config file error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file error",
        "classDescription": "class contained all basic information/functinality of all bytes config file error of the core"
    }
