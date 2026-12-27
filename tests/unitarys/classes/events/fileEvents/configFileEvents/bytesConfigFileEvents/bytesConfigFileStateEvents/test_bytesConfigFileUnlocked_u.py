"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileUnlocked
    target = BytesConfigFileTarget()
    mothers = (BytesFileUnlocked, ConfigFileUnlocked, BytesConfigFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesConfigFileStateEvent",
        "event": "bytes config file unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file unlocked event",
        "classDescription": "class contained all basic information/functinality of a bytes config file unlocked event"
    }
