"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileWriteEvents.bytesConfigFileWritten import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileWritten_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileWritten

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileWritten
    target = BytesConfigFileTarget()
    mothers = (BytesFileWritten, ConfigFileWritten, BytesConfigFileWriteEvent)
    defaultValues = {
        "fileAction": "write",
        "eventType": "bytesConfigFileWriteEvent",
        "event": "bytes config file written",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file written event",
        "classDescription": "class contained all basic information/functinality of a bytes config file written event"
    }
