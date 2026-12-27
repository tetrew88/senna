"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderRegistered
    target = FolderTarget()
    mothers = (FolderStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "folderStorageEvent",
        "event": "folder registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder registered event",
        "classDescription": "class contained all basic information/functinality of a folder registered event"
    }
