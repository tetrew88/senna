"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileConformityChecked
    target = BytesConfigFileTarget()
    mothers = (BytesFileConformityChecked, ConfigFileConformityChecked, BytesConfigFileStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesConfigFileStateEvent",
        "event": "bytes config file conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file conformity checked event",
        "classDescription": "class contained all basic information/functinality of a bytes config file conformity checked event"
    }
