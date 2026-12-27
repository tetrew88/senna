"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileComparisonEvents.bytesFileDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_bytesFileDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the BytesFileDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = BytesFileDiffChecked
    target = BytesFileTarget()
    mothers = (FileDiffChecked, BytesFileComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesFileComparisonEvent",
        "event": "bytes file diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file diff checked event",
        "classDescription": "class contained all basic information/functinality of a bytes file diff checked event"
    }
