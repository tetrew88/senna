"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileActivated
    target = BytesConfigFileTarget()
    mothers = (BytesFileActivated, ConfigFileActivated, BytesConfigFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesConfigFileStateEvent",
        "event": "bytes config file activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file activated event",
        "classDescription": "class contained all basic information/functinality of a bytes config file activated event"
    }
