"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileCloned import *
from tests.commons.commonOperationTests_u import *

class Test_bytesLogFileCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = BytesLogFileCloned
    target = BytesLogFileTarget()
    mothers = (BytesFileCloned, LogFileCloned, BytesLogFileLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "bytesLogFileLifeCycleEvent",
        "event": "bytes log file cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file cloned event",
        "classDescription": "class contained all basic information/functinality of a bytes log file cloned event"
    }
