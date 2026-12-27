"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFolderSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFolderSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFolderSourceName
    target = FolderTarget()
    mothers = (FolderMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "folderMetadataError",
        "event": "failed update folder source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update folder source name error",
        "classDescription": "class contained all basic information/functinality of a failed update folder source name error"
    }
