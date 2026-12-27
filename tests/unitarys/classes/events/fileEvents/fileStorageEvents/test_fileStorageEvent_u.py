"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileStorageEvent
    target = FileTarget()
    mothers = (ClassStorageEvent, FileEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "fileStorageEvent",
        "event": "file storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file storage event",
        "classDescription": "class contained all basic information/functinality of a file storage event"
    }
