"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderExpired
    target = FolderTarget()
    mothers = (FolderLifeCycleEvent,)
    defaultValues = {
        "eventType": "folderLifeCycleEvent",
        "event": "folder expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder expired event",
        "classDescription": "class contained all basic information/functinality of a folder expired event"
    }
