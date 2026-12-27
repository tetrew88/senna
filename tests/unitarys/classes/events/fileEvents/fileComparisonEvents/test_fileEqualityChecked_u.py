"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileComparisonEvents.fileEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_fileEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the FileEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = FileEqualityChecked
    target = FileTarget()
    mothers = (FileComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "fileComparisonEvent",
        "event": "file equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file equality checked event",
        "classDescription": "class contained all basic information/functinality of a file equality checked event"
    }
