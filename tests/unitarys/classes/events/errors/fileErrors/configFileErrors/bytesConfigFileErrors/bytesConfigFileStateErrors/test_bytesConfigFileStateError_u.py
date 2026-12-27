"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileStateError
    target = BytesConfigFileTarget()
    mothers = (BytesFileStateError, ConfigFileStateError, BytesConfigFileError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "bytesConfigFileStateError",
        "event": "bytes config file state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file state error",
        "classDescription": "class contained all basic information/functinality of all bytes config file state error of the core"
    }
