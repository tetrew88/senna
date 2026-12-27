"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileConformityChecked
    target = BytesLogFileTarget()
    mothers = (BytesFileConformityChecked, LogFileConformityChecked, BytesLogFileStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesLogFileStateEvent",
        "event": "bytes log file conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file conformity checked event",
        "classDescription": "class contained all basic information/functinality of a bytes log file conformity checked event"
    }
