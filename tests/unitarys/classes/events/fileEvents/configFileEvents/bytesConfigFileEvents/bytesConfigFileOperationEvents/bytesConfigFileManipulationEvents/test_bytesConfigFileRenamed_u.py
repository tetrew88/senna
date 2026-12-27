"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileManipulationEvents.bytesConfigFileRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileRenamed
    target = BytesConfigFileTarget()
    mothers = (BytesFileRenamed, ConfigFileRenamed, BytesConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "bytesConfigFileManipulationEvent",
        "event": "bytes config file renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file renamed event",
        "classDescription": "class contained all basic information/functinality of a bytes config file renamed event"
    }
