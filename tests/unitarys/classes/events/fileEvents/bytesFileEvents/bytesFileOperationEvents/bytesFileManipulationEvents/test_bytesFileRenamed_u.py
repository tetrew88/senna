"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileRenamed
    target = BytesFileTarget()
    mothers = (FileRenamed, BytesFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "bytesFileManipulationEvent",
        "event": "bytes file renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file renamed event",
        "classDescription": "class contained all basic information/functinality of a bytes file renamed event"
    }
