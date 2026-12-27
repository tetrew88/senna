"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileCreated
    target = BytesConfigFileTarget()
    mothers = (BytesFileCreated, ConfigFileCreated, BytesConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "bytesConfigFileLifeCycleEvent",
        "event": "bytes config file created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file created event",
        "classDescription": "class contained all basic information/functinality of a bytes config file created event"
    }
