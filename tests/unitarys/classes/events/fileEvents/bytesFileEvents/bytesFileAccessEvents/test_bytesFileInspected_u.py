"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileInspected
    target = BytesFileTarget()
    mothers = (FileInspected, BytesFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "bytesFileAccessEvent",
        "event": "bytes file inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file inspected event",
        "classDescription": "class contained all basic information/functinality of a bytes file inspected event"
    }
