"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileDisabled
    target = BytesLogFileTarget()
    mothers = (BytesFileDisabled, LogFileDisabled, BytesLogFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesLogFileStateEvent",
        "event": "bytes log file disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file disabled event",
        "classDescription": "class contained all basic information/functinality of a bytes log file disabled event"
    }
