"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileStateChanged
    target = BytesConfigFileTarget()
    mothers = (BytesFileStateChanged, ConfigFileStateChanged, BytesConfigFileStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "bytesConfigFileStateEvent",
        "event": "bytes config file state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file state changed event",
        "classDescription": "class contained all basic information/functinality of a bytes config file state changed event"
    }
