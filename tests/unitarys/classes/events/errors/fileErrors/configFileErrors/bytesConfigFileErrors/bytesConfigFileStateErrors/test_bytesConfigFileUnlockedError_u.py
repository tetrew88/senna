"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileUnlockedError
    target = BytesConfigFileTarget()
    mothers = (BytesFileUnlockedError, ConfigFileUnlockedError, BytesConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesConfigFileStateError",
        "event": "bytes config file unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bytes config file unlocked error",
        "classDescription": "class contained all basic information/functinality of a bytes config file unlocked error"
    }
