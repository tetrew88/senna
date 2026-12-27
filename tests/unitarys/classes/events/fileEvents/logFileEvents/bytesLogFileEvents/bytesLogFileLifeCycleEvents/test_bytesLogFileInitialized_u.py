"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileInitialized
    target = BytesLogFileTarget()
    mothers = (BytesFileInitialized, LogFileInitialized, BytesLogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "bytesLogFileLifeCycleEvent",
        "event": "bytes log file initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file initialized event",
        "classDescription": "class contained all basic information/functinality of a bytes log file initialized event"
    }
