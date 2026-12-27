"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileOperationEvent
    target = BytesFileTarget()
    mothers = (FileOperationEvent, BytesFileEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesFileOperationEvent",
        "event": "bytes file operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file operation event",
        "classDescription": "class contained all basic information/functinality of all bytes file operation event of the core"
    }
