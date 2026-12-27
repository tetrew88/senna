"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileComparisonEvents.bytesLogFileComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_bytesLogFileComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = BytesLogFileComparisonEvent
    target = BytesLogFileTarget()
    mothers = (BytesFileComparisonEvent, LogFileComparisonEvent, BytesLogFileEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesLogFileComparisonEvent",
        "event": "bytes log file comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file comparison event",
        "classDescription": "class contained all basic information/functinality of a bytes log file comparison event"
    }
