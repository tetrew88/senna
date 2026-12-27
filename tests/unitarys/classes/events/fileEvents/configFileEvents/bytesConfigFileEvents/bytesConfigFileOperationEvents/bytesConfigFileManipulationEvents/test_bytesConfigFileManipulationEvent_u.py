"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileManipulationEvents.bytesConfigFileManipulationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileManipulationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileManipulationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileManipulationEvent
    target = BytesConfigFileTarget()
    mothers = (BytesFileManipulationEvent, ConfigFileManipulationEvent, BytesConfigFileOperationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "bytesConfigFileManipulationEvent",
        "event": "bytes config file manipulation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file manipulation event",
        "classDescription": "class contained all basic information/functinality of a bytes config file manipulation event"
    }
