"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileWriteEvents.bytesFileWritten import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileWritten_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileWritten

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileWritten
    target = BytesFileTarget()
    mothers = (FileWritten, BytesFileWriteEvent)
    defaultValues = {
        "fileAction": "write",
        "eventType": "bytesFileWriteEvent",
        "event": "bytes file written",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file written event",
        "classDescription": "class contained all basic information/functinality of a bytes file written event"
    }
