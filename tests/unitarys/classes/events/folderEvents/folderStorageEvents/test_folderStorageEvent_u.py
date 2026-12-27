"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderStorageEvent
    target = FolderTarget()
    mothers = (ClassStorageEvent, FolderEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "folderStorageEvent",
        "event": "folder storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder storage event",
        "classDescription": "class contained all basic information/functinality of a folder storage event"
    }
