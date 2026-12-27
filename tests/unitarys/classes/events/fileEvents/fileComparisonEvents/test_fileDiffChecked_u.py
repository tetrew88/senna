"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileComparisonEvents.fileDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_fileDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the FileDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = FileDiffChecked
    target = FileTarget()
    mothers = (FileComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "fileComparisonEvent",
        "event": "file diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file diff checked event",
        "classDescription": "class contained all basic information/functinality of a file diff checked event"
    }
