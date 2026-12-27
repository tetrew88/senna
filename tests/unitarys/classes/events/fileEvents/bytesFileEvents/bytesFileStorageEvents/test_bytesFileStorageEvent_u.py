"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileStorageEvent
    target = BytesFileTarget()
    mothers = (FileStorageEvent, BytesFileEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "bytesFileStorageEvent",
        "event": "bytes file storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file storage event",
        "classDescription": "class contained all basic information/functinality of a bytes file storage event"
    }
