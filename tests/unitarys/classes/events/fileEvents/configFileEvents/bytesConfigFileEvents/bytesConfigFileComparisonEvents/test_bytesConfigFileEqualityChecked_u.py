"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileComparisonEvents.bytesConfigFileEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_bytesConfigFileEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = BytesConfigFileEqualityChecked
    target = BytesConfigFileTarget()
    acceptedComparedClasses = [BytesFile]
    mothers = (BytesFileEqualityChecked, ConfigFileEqualityChecked, BytesConfigFileComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesConfigFileComparisonEvent",
        "event": "bytes config file equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file equality checked event",
        "classDescription": "class contained all basic information/functinality of a bytes config file equality checked event"
    }
