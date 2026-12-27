"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFilePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFilePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFilePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFilePriorityChanged
    target = BytesConfigFileTarget()
    mothers = (BytesFilePriorityChanged, ConfigFilePriorityChanged, BytesConfigFileStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "bytesConfigFileStateEvent",
        "event": "bytes config file priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file priority changed event",
        "classDescription": "class contained all basic information/functinality of a bytes config file priority changed event"
    }
