"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileWriteEvents.bytesConfigFileWriteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileWriteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileWriteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileWriteEvent
    target = BytesConfigFileTarget()
    mothers = (BytesFileWriteEvent, ConfigFileWriteEvent, BytesConfigFileOperationEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesConfigFileWriteEvent",
        "event": "bytes config file write event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file write event",
        "classDescription": "class contained all basic information/functinality of a bytes config file write event"
    }
