"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderIdentityUpdated
    target = FolderTarget()
    mothers = (FolderMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "folderMetadataEvent",
        "event": "folder identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder identity updated event",
        "classDescription": "class contained all basic information/functinality of a folder identity updated event"
    }
