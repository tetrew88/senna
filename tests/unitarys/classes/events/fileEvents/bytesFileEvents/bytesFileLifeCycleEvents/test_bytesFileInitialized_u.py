"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileInitialized
    target = BytesFileTarget()
    mothers = (FileInitialized, BytesFileLifeCycleEvent)
    defaultValues = {
        "eventType": "bytesFileLifeCycleEvent",
        "event": "bytes file initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file initialized event",
        "classDescription": "class contained all basic information/functinality of a bytes file initialized event"
    }
