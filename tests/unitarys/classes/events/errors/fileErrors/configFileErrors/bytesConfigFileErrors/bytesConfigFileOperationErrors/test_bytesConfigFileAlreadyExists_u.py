"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileAlreadyExists
    target = BytesConfigFileTarget()
    mothers = (BytesFileAlreadyExists, ConfigFileAlreadyExists, BytesConfigFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesConfigFileOperationError",
        "event": "bytes config file already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bytes config file already exists error",
        "classDescription": "class contained all basic information/functinality of a bytes config file already exists error"
    }
