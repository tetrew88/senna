"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileCreated
    target = BytesFileTarget()
    mothers = (FileCreated, BytesFileLifeCycleEvent)
    defaultValues = {
        "eventType": "bytesFileLifeCycleEvent",
        "event": "bytes file created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file created event",
        "classDescription": "class contained all basic information/functinality of a bytes file created event"
    }
