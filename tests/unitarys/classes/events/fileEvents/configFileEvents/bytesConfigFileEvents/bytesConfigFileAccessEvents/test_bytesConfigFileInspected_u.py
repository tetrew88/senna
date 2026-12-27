"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileInspected
    target = BytesConfigFileTarget()
    mothers = (BytesFileInspected, ConfigFileInspected, BytesConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "bytesConfigFileAccessEvent",
        "event": "bytes config file inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file inspected event",
        "classDescription": "class contained all basic information/functinality of a bytes config file inspected event"
    }
