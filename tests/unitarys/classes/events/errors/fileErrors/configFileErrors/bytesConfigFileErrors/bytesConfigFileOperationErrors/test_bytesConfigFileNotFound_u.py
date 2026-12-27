"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileNotFound
    target = BytesConfigFileTarget()
    mothers = (BytesFileNotFound, ConfigFileNotFound, BytesConfigFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesConfigFileOperationError",
        "event": "bytes config file not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of bytes config file not found error",
        "classDescription": "class contained all basic information/functinality of a bytes config file not found error"
    }
