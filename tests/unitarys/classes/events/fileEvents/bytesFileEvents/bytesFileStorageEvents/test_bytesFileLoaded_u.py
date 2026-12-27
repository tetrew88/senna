"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileLoaded
    target = BytesFileTarget()
    mothers = (FileLoaded, BytesFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "bytesFileStorageEvent",
        "event": "bytes file loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file loaded event",
        "classDescription": "class contained all basic information/functinality of a bytes file loaded event"
    }
