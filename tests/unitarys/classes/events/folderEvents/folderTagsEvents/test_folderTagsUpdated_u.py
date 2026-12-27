"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderTagsUpdated
    target = FolderTarget()
    mothers = (FolderTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "folderTagsEvent",
        "event": "folder tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder tags updated event",
        "classDescription": "class contained all basic information/functinality of a folder tags updated event"
    }
