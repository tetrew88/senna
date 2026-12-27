"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.bytesConfigFileWriteError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileWriteError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileWriteError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileWriteError
    target = BytesConfigFileTarget()
    mothers = (BytesFileWriteError, ConfigFileWriteError, BytesConfigFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesConfigFileWriteError",
        "event": "bytes config file write error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes config file write error",
        "classDescription": "class contained all basic information/functinality of all bytes config file write error of the core"
    }
