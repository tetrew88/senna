"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileWriteEvents.bytesFileAppended import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileAppended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileAppended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileAppended
    target = BytesFileTarget()
    mothers = (FileAppended, BytesFileWriteEvent)
    defaultValues = {
        "fileAction": "append",
        "eventType": "bytesFileWriteEvent",
        "event": "bytes file appended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file appended event",
        "classDescription": "class contained all basic information/functinality of a bytes file appended event"
    }
