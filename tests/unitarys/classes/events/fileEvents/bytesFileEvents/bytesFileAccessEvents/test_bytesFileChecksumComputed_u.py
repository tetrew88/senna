"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileChecksumComputed import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileChecksumComputed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileChecksumComputed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileChecksumComputed
    target = BytesFileTarget()
    mothers = (FileChecksumComputed, BytesFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "bytesFileAccessEvent",
        "event": "bytes file checksum computed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file checksum computed event",
        "classDescription": "class contained all basic information/functinality of a bytes file checksum computed event"
    }
