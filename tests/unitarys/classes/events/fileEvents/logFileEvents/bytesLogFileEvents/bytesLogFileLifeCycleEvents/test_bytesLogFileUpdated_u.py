"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileUpdated
    target = BytesLogFileTarget()
    mothers = (BytesFileUpdated, LogFileUpdated, BytesLogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "bytesLogFileLifeCycleEvent",
        "event": "bytes log file updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file updated event",
        "classDescription": "class contained all basic information/functinality of a bytes log file updated event"
    }
