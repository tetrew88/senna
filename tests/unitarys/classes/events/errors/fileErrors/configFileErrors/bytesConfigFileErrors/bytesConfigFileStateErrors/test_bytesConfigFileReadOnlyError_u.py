"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileReadOnlyError
    target = BytesConfigFileTarget()
    mothers = (BytesFileReadOnlyError, ConfigFileReadOnlyError, BytesConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesConfigFileStateError",
        "event": "bytes config file read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of bytes config file read only error",
        "classDescription": "class contained all basic information/functinality of a bytes config file read only error"
    }
