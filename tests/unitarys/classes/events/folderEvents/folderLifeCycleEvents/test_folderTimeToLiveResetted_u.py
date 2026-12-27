"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderTimeToLiveResetted
    target = FolderTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (FolderTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "folderLifeCycleEvent",
        "event": "folder time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a folder time to live resetted event"
    }
