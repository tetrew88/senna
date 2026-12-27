"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileAnalyzed import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileAnalyzed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileAnalyzed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileAnalyzed
    target = BytesFileTarget()
    mothers = (BytesFileAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "bytesFileAccessEvent",
        "event": "bytes file analyzed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file analyzed event",
        "classDescription": "class contained all basic information/functinality of a bytes file analyzed event"
    }
