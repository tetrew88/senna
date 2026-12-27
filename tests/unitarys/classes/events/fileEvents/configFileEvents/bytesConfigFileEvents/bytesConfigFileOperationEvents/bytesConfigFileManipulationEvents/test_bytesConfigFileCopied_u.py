"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileManipulationEvents.bytesConfigFileCopied import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileCopied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileCopied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileCopied
    target = BytesConfigFileTarget()
    mothers = (BytesFileCopied, ConfigFileCopied, BytesConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "bytesConfigFileManipulationEvent",
        "event": "bytes config file copied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file copied event",
        "classDescription": "class contained all basic information/functinality of a bytes config file copied event"
    }
