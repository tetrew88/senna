"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileModificationDenied
    target = BytesFileTarget()
    mothers = (FileModificationDenied, BytesFileStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "bytesFileStateEvent",
        "event": "bytes file modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of bytes file modification denied event",
        "classDescription": "class contained all basic information/functinality of a bytes file modification denied event"
    }
