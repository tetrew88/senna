"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileSaved
    target = BytesFileTarget()
    mothers = (FileSaved, BytesFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "bytesFileStorageEvent",
        "event": "bytes file saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file saved event",
        "classDescription": "class contained all basic information/functinality of a bytes file saved event"
    }
