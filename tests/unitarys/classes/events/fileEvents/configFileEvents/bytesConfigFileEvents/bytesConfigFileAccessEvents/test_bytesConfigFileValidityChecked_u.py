"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileValidityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileValidityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileValidityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileValidityChecked
    target = BytesConfigFileTarget()
    mothers = (ConfigFileValidityChecked, BytesConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesConfigFileAccessEvent",
        "event": "bytes config file validity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file validity checked event",
        "classDescription": "class contained all basic information/functinality of a bytes config file validity checked event"
    }
