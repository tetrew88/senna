"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderTimeToLiveUpdated
    target = FolderTarget()
    mothers = (FolderLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "folderLifeCycleEvent",
        "event": "folder time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder time to live updated event",
        "classDescription": "class contained all basic information/functinality of a folder time to live updated event"
    }
