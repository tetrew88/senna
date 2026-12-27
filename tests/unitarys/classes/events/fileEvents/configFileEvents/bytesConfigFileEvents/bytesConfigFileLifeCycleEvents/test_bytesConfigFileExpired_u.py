"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileExpired
    target = BytesConfigFileTarget()
    mothers = (BytesFileExpired, ConfigFileExpired, BytesConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "bytesConfigFileLifeCycleEvent",
        "event": "bytes config file expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file expired event",
        "classDescription": "class contained all basic information/functinality of a bytes config file expired event"
    }
