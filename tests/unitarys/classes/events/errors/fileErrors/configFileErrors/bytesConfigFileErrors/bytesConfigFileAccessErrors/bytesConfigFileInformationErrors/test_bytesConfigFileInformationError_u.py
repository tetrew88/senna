"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.bytesConfigFileInformationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileInformationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileInformationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileInformationError
    target = BytesConfigFileTarget()
    mothers = (BytesFileInformationError, ConfigFileInformationError, BytesConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesConfigFileInformationError",
        "event": "bytes config file information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes config file information error",
        "classDescription": "class contained all basic information/functinality of a bytes config file information error"
    }
