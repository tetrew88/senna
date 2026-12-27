"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFolderDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFolderDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFolderDescription
    target = FolderTarget()
    mothers = (FolderMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "folderMetadataError",
        "event": "failed update folder description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update folder description error",
        "classDescription": "class contained all basic information/functinality of a failed update folder description error"
    }
