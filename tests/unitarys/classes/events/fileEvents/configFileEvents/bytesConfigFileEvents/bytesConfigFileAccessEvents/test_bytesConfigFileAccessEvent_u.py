"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileAccessEvent
    target = BytesConfigFileTarget()
    mothers = (BytesFileAccessEvent, ConfigFileAccessEvent, BytesConfigFileEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesConfigFileAccessEvent",
        "event": "bytes config file access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file access event",
        "classDescription": "class contained all basic information/functinality of a bytes config file access event"
    }
