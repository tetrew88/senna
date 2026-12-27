"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileEvent
    target = BytesConfigFileTarget()
    mothers = (BytesFileEvent, ConfigFileEvent)
    defaultValues = {
        "eventType": "bytesConfigFileEvent",
        "event": "bytes config file event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file event",
        "classDescription": "class contained all basic information/functinality of all bytes config file event of the core"
    }
