"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileAccessDenied
    target = BytesConfigFileTarget()
    mothers = (BytesFileAccessDenied, ConfigFileAccessDenied, BytesConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesConfigFileAccessError",
        "event": "bytes config file access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of bytes config file access denied error",
        "classDescription": "class contained all basic information/functinality of a bytes config file access denied error"
    }
