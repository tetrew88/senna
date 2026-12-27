"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderExtraDataUpdated
    target = FolderTarget()
    mothers = (FolderMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "folderMetadataEvent",
        "event": "folder extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder extra data updated event",
        "classDescription": "class contained all basic information/functinality of a folder extra data updated event"
    }
