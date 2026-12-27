"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileOperationEvent
    target = BytesConfigFileTarget()
    mothers = (BytesFileOperationEvent, ConfigFileOperationEvent, BytesConfigFileEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesConfigFileOperationEvent",
        "event": "bytes config file operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file operation event",
        "classDescription": "class contained all basic information/functinality of all bytes config file operation event of the core"
    }
