"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileComparisonEvents.bytesLogFileEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_bytesLogFileEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = BytesLogFileEqualityChecked
    target = BytesLogFileTarget()
    acceptedComparedClasses = [BytesFile]
    mothers = (BytesFileEqualityChecked, LogFileEqualityChecked, BytesLogFileComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesLogFileComparisonEvent",
        "event": "bytes log file equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file equality checked event",
        "classDescription": "class contained all basic information/functinality of a bytes log file equality checked event"
    }
