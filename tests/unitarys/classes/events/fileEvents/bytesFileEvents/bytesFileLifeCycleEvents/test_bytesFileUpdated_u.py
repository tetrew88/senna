"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileUpdated
    target = BytesFileTarget()
    mothers = (FileUpdated, BytesFileLifeCycleEvent)
    defaultValues = {
        "eventType": "bytesFileLifeCycleEvent",
        "event": "bytes file updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file updated event",
        "classDescription": "class contained all basic information/functinality of a bytes file updated event"
    }
