"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileAccessError
    target = BytesConfigFileTarget()
    mothers = (BytesFileAccessError, ConfigFileAccessError, BytesConfigFileError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesConfigFileAccessError",
        "event": "bytes config file access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of bytes config file access error",
        "classDescription": "class contained all basic information/functinality of all bytes config file access error of the core"
    }
