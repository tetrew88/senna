"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileStateEvent
    target = BytesConfigFileTarget()
    mothers = (BytesFileStateEvent, ConfigFileStateEvent, BytesConfigFileEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "bytesConfigFileStateEvent",
        "event": "bytes config file state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file state event",
        "classDescription": "class contained all basic information/functinality of a bytes config file state event"
    }
