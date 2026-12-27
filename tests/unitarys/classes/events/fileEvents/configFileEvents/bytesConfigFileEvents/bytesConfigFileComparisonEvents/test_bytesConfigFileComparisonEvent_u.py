"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileComparisonEvents.bytesConfigFileComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_bytesConfigFileComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = BytesConfigFileComparisonEvent
    target = BytesConfigFileTarget()
    mothers = (BytesFileComparisonEvent, ConfigFileComparisonEvent, BytesConfigFileEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesConfigFileComparisonEvent",
        "event": "bytes config file comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file comparison event",
        "classDescription": "class contained all basic information/functinality of a bytes config file comparison event"
    }
