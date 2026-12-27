"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileAnalyzed import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileAnalyzed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileAnalyzed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileAnalyzed
    target = BytesLogFileTarget()
    mothers = (BytesFileAnalyzed, LogFileAnalyzed, BytesLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "bytesLogFileAccessEvent",
        "event": "bytes log file analyzed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file analyzed event",
        "classDescription": "class contained all basic information/functinality of a bytes log file analyzed event"
    }
