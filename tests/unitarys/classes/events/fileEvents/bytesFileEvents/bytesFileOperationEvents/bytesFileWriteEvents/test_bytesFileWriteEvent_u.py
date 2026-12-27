"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileWriteEvents.bytesFileWriteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileWriteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileWriteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileWriteEvent
    target = BytesFileTarget()
    mothers = (FileWriteEvent, BytesFileOperationEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesFileWriteEvent",
        "event": "bytes file write event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file write event",
        "classDescription": "class contained all basic information/functinality of a bytes file write event"
    }
