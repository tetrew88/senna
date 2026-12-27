"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileLocked
    target = BytesConfigFileTarget()
    mothers = (BytesFileLocked, ConfigFileLocked, BytesConfigFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesConfigFileStateEvent",
        "event": "bytes config file locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file locked event",
        "classDescription": "class contained all basic information/functinality of a bytes config file locked event"
    }
