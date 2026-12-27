"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileManipulationEvents.bytesConfigFileMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileMoved
    target = BytesConfigFileTarget()
    mothers = (BytesFileMoved, ConfigFileMoved, BytesConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "bytesConfigFileManipulationEvent",
        "event": "bytes config file moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file moved event",
        "classDescription": "class contained all basic information/functinality of a bytes config file moved event"
    }
