"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileCreated
    target = BytesLogFileTarget()
    mothers = (BytesFileCreated, LogFileCreated, BytesLogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "bytesLogFileLifeCycleEvent",
        "event": "bytes log file created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file created event",
        "classDescription": "class contained all basic information/functinality of a bytes log file created event"
    }
