"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileChecksumComputed import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileChecksumComputed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileChecksumComputed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileChecksumComputed
    target = FileTarget()
    mothers = (FileAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "fileAccessEvent",
        "event": "file checksum computed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file checksum computed event",
        "classDescription": "class contained all basic information/functinality of a file checksum computed event"
    }
