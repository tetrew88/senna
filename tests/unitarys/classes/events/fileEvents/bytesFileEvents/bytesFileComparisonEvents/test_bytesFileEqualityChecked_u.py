"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileComparisonEvents.bytesFileEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_bytesFileEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the BytesFileEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = BytesFileEqualityChecked
    target = BytesFileTarget()
    mothers = (FileEqualityChecked, BytesFileComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesFileComparisonEvent",
        "event": "bytes file equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file equality checked event",
        "classDescription": "class contained all basic information/functinality of a bytes file equality checked event"
    }
