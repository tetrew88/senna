"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileCopied import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileCopied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileCopied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileCopied
    target = BytesFileTarget()
    mothers = (FileCopied, BytesFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "bytesFileManipulationEvent",
        "event": "bytes file copied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file copied event",
        "classDescription": "class contained all basic information/functinality of a bytes file copied event"
    }
