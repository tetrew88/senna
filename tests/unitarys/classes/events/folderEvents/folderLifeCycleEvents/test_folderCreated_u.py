"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderCreated
    target = FolderTarget()
    mothers = (FolderLifeCycleEvent,)
    defaultValues = {
        "eventType": "folderLifeCycleEvent",
        "event": "folder created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder created event",
        "classDescription": "class contained all basic information/functinality of a folder created event"
    }
