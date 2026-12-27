"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderSaved
    target = FolderTarget()
    mothers = (FolderStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "folderStorageEvent",
        "event": "folder saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder saved event",
        "classDescription": "class contained all basic information/functinality of a folder saved event"
    }
