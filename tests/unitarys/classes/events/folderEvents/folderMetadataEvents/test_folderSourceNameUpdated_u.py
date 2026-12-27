"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderSourceNameUpdated
    target = FolderTarget()
    mothers = (FolderMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "folderMetadataEvent",
        "event": "folder source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder source name updated event",
        "classDescription": "class contained all basic information/functinality of a folder source name updated event"
    }
