"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileInactiveError
    target = BytesConfigFileTarget()
    mothers = (BytesFileInactiveError, ConfigFileInactiveError, BytesConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesConfigFileStateError",
        "event": "bytes config file inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bytes config file inactive error",
        "classDescription": "class contained all basic information/functinality of a bytes config file inactive error"
    }
