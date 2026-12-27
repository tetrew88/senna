"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileLockedError
    target = BytesConfigFileTarget()
    mothers = (BytesFileLockedError, ConfigFileLockedError, BytesConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesConfigFileStateError",
        "event": "bytes config file locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of bytes config file locked error",
        "classDescription": "class contained all basic information/functinality of a bytes config file locked error"
    }
