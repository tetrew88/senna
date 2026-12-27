"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileActivated
    target = BytesLogFileTarget()
    mothers = (BytesFileActivated, LogFileActivated, BytesLogFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesLogFileStateEvent",
        "event": "bytes log file activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file activated event",
        "classDescription": "class contained all basic information/functinality of a bytes log file activated event"
    }
