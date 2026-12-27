"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileModificationDenied
    target = BytesConfigFileTarget()
    mothers = (BytesFileModificationDenied, ConfigFileModificationDenied, BytesConfigFileStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "bytesConfigFileStateEvent",
        "event": "bytes config file modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of bytes config file modification denied event",
        "classDescription": "class contained all basic information/functinality of a bytes config file modification denied event"
    }
