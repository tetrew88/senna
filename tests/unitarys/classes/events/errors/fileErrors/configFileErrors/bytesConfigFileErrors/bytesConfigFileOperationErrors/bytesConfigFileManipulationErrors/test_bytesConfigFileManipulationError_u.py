"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileManipulationErrors.bytesConfigFileManipulationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileManipulationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileManipulationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileManipulationError
    target = BytesConfigFileTarget()
    mothers = (BytesFileManipulationError, ConfigFileManipulationError, BytesConfigFileOperationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "bytesConfigFileManipulationError",
        "event": "bytes config file manipulation error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes config file manipulation error",
        "classDescription": "class contained all basic information/functinality of all bytes config file manipulation error of the core"
    }
