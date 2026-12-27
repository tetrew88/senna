"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderDescriptionUpdated
    target = FolderTarget()
    mothers = (FolderMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "folderMetadataEvent",
        "event": "folder description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder description updated event",
        "classDescription": "class contained all basic information/functinality of a folder description updated event"
    }
