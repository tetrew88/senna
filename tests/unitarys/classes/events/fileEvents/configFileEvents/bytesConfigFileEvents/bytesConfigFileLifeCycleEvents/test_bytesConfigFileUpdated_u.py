"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileUpdated
    target = BytesConfigFileTarget()
    mothers = (BytesFileUpdated, ConfigFileUpdated, BytesConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "bytesConfigFileLifeCycleEvent",
        "event": "bytes config file updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file updated event",
        "classDescription": "class contained all basic information/functinality of a bytes config file updated event"
    }
