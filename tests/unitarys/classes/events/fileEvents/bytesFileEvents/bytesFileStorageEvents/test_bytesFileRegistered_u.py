"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileRegistered
    target = BytesFileTarget()
    mothers = (FileRegistered, BytesFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "bytesFileStorageEvent",
        "event": "bytes file registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file registered event",
        "classDescription": "class contained all basic information/functinality of a bytes file registered event"
    }
