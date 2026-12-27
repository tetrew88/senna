"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderPathUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderPathUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderPathUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderPathUpdated
    target = FolderTarget()
    mothers = (FolderMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "folderPath",
        "eventType": "folderMetadataEvent",
        "event": "folder path updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder path updated event",
        "classDescription": "class contained all basic information/functinality of a folder path updated event"
    }
