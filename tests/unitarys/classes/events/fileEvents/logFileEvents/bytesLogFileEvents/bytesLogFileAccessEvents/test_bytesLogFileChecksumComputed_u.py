"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileChecksumComputed import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileChecksumComputed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileChecksumComputed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileChecksumComputed
    target = BytesLogFileTarget()
    mothers = (BytesFileChecksumComputed, LogFileChecksumComputed, BytesLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "bytesLogFileAccessEvent",
        "event": "bytes log file checksum computed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file checksum computed event",
        "classDescription": "class contained all basic information/functinality of a bytes log file checksum computed event"
    }
