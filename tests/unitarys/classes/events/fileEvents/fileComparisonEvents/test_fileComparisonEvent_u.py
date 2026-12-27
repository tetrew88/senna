"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileComparisonEvents.fileComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_fileComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FileComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FileComparisonEvent
    target = FileTarget()
    mothers = (ClassComparisonEvent, FileEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "fileComparisonEvent",
        "event": "file comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file comparison event",
        "classDescription": "class contained all basic information/functinality of a file comparison event"
    }
