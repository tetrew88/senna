"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileInitialized
    target = BytesConfigFileTarget()
    mothers = (BytesFileInitialized, ConfigFileInitialized, BytesConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "bytesConfigFileLifeCycleEvent",
        "event": "bytes config file initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file initialized event",
        "classDescription": "class contained all basic information/functinality of a bytes config file initialized event"
    }
