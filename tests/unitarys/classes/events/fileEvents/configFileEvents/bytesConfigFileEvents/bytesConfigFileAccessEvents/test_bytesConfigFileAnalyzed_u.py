"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileAnalyzed import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileAnalyzed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileAnalyzed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileAnalyzed
    target = BytesConfigFileTarget()
    mothers = (BytesFileAnalyzed, BytesConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "bytesConfigFileAccessEvent",
        "event": "bytes config file analyzed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file analyzed event",
        "classDescription": "class contained all basic information/functinality of a bytes config file analyzed event"
    }
