"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileCompletenessChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileCompletenessChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileCompletenessChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileCompletenessChecked
    target = BytesConfigFileTarget()
    mothers = (ConfigFileCompletenessChecked, BytesConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesConfigFileAccessEvent",
        "event": "bytes config file completeness checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file completeness checked event",
        "classDescription": "class contained all basic information/functinality of a bytes config file completeness checked event"
    }
