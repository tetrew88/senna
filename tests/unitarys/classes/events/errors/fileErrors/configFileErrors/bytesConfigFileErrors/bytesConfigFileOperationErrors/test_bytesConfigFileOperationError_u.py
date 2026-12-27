"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileOperationError
    target = BytesConfigFileTarget()
    mothers = (BytesFileOperationError, ConfigFileOperationError, BytesConfigFileError)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesConfigFileOperationError",
        "event": "bytes config file operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file operation error",
        "classDescription": "class contained all basic information/functinality of all bytes config file operation error of the core"
    }
