"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileUnregistered
    target = BytesFileTarget()
    mothers = (FileUnregistered, BytesFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "bytesFileStorageEvent",
        "event": "bytes file unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file unregistered event",
        "classDescription": "class contained all basic information/functinality of a bytes file unregistered event"
    }
