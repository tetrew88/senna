"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileDeleted
    target = BytesFileTarget()
    mothers = (FileDeleted, BytesFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "bytesFileManipulationEvent",
        "event": "bytes file deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file deleted event",
        "classDescription": "class contained all basic information/functinality of a bytes file deleted event"
    }
