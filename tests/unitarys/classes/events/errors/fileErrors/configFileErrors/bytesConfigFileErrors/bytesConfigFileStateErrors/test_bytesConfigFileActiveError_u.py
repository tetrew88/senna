"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileActiveError
    target = BytesConfigFileTarget()
    mothers = (BytesFileActiveError, ConfigFileActiveError, BytesConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesConfigFileStateError",
        "event": "bytes config file active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bytes config file active error",
        "classDescription": "class contained all basic information/functinality of a bytes config file active error"
    }
