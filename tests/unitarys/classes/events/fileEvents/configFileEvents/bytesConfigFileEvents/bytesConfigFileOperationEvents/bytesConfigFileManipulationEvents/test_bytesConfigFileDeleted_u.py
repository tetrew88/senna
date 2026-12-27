"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileManipulationEvents.bytesConfigFileDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileDeleted
    target = BytesConfigFileTarget()
    mothers = (BytesFileDeleted, ConfigFileDeleted, BytesConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "bytesConfigFileManipulationEvent",
        "event": "bytes config file deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file deleted event",
        "classDescription": "class contained all basic information/functinality of a bytes config file deleted event"
    }
