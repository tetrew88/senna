"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileComparisonEvents.bytesLogFileDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_bytesLogFileDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = BytesLogFileDiffChecked
    target = BytesLogFileTarget()
    mothers = (BytesFileDiffChecked, LogFileDiffChecked, BytesLogFileComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesLogFileComparisonEvent",
        "event": "bytes log file diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file diff checked event",
        "classDescription": "class contained all basic information/functinality of a bytes log file diff checked event"
    }
