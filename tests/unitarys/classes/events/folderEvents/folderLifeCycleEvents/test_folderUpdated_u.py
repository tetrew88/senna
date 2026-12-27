"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderUpdated
    target = FolderTarget()
    mothers = (FolderLifeCycleEvent,)
    defaultValues = {
        "eventType": "folderLifeCycleEvent",
        "event": "folder updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder updated event",
        "classDescription": "class contained all basic information/functinality of a folder updated event"
    }
