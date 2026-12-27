"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderTagAdded
    target = FolderTarget()
    mothers = (FolderTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "folderTagsEvent",
        "event": "folder tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder tag added event",
        "classDescription": "class contained all basic information/functinality of a folder tag added event"
    }
