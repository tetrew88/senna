"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileWriteEvents.bytesConfigFileAppended import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileAppended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileAppended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileAppended
    target = BytesConfigFileTarget()
    mothers = (BytesFileAppended, ConfigFileAppended, BytesConfigFileWriteEvent)
    defaultValues = {
        "fileAction": "append",
        "eventType": "bytesConfigFileWriteEvent",
        "event": "bytes config file appended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file appended event",
        "classDescription": "class contained all basic information/functinality of a bytes config file appended event"
    }
