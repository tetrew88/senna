"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderUnregistered
    target = FolderTarget()
    mothers = (FolderStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "folderStorageEvent",
        "event": "folder unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder unregistered event",
        "classDescription": "class contained all basic information/functinality of a folder unregistered event"
    }
