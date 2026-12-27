"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileWriteEvents.bytesConfigFileContentUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileContentUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileContentUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileContentUpdated
    target = BytesConfigFileTarget()
    mothers = (ConfigFileContentUpdated, BytesConfigFileWriteEvent)
    defaultValues = {
        "modifiedKeys": [],
        "fileAction": "update",
        "eventType": "bytesConfigFileWriteEvent",
        "event": "bytes config file content updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file content updated event",
        "classDescription": "class contained all basic information/functinality of a bytes config file content updated event"
    }
