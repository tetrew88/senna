"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileDisabled
    target = BytesConfigFileTarget()
    mothers = (BytesFileDisabled, ConfigFileDisabled, BytesConfigFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesConfigFileStateEvent",
        "event": "bytes config file disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file disabled event",
        "classDescription": "class contained all basic information/functinality of a bytes config file disabled event"
    }
