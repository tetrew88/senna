"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileLifeCycleEvent
    target = BytesConfigFileTarget()
    mothers = (BytesFileLifeCycleEvent, ConfigFileLifeCycleEvent, BytesConfigFileEvent)
    defaultValues = {
        "eventType": "bytesConfigFileLifeCycleEvent",
        "event": "bytes config file life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file life cycle event",
        "classDescription": "class contained all basic information/functinality of a bytes config file life cycle event"
    }
