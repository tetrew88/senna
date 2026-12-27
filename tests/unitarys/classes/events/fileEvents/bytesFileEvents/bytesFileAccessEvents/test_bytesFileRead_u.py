"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileRead import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileRead_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileRead

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileRead
    target = BytesFileTarget()
    mothers = (FileRead, BytesFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesFileAccessEvent",
        "event": "bytes file read",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file read event",
        "classDescription": "class contained all basic information/functinality of a bytes file read event"
    }
