"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileLocked
    target = BytesFileTarget()
    mothers = (FileLocked, BytesFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesFileStateEvent",
        "event": "bytes file locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file locked event",
        "classDescription": "class contained all basic information/functinality of a bytes file locked event"
    }
