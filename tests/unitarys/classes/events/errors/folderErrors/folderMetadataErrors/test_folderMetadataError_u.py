"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.folderMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderMetadataError
    target = FolderTarget()
    mothers = (ClassMetadataError, FolderError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "folderMetadataError",
        "event": "folder metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of folder metadata error",
        "classDescription": "class contained all basic information/functinality of all folder metadata error of the core"
    }
