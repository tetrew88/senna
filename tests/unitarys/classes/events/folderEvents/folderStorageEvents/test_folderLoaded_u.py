"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderLoaded
    target = FolderTarget()
    mothers = (FolderStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "folderStorageEvent",
        "event": "folder loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder loaded event",
        "classDescription": "class contained all basic information/functinality of a folder loaded event"
    }
