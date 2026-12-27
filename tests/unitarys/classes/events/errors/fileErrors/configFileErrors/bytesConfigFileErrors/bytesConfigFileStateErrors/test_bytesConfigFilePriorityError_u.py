"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFilePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFilePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFilePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFilePriorityError
    target = BytesConfigFileTarget()
    mothers = (BytesFilePriorityError, ConfigFilePriorityError, BytesConfigFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "bytesConfigFileStateError",
        "event": "bytes config file priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of bytes config file priority error",
        "classDescription": "class contained all basic information/functinality of a bytes config file priority error"
    }
