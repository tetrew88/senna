"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderCopied import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderCopied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderCopied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderCopied
    target = FolderTarget()
    mothers = (FolderManipulationEvent,)
    defaultValues = {
        "destinationPath": "",
        "folderAction": "copy",
        "eventType": "folderManipulationEvent",
        "event": "folder copied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder copied event",
        "classDescription": "class contained all basic information/functinality of a folder copied event"
    }
