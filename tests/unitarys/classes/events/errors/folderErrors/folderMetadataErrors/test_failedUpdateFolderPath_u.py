"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFolderPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFolderPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFolderPath
    target = FolderTarget()
    mothers = (FolderMetadataError,)
    defaultValues = {
        "metadataField": "folderPath",
        "modifiedKeys": ['folderPath'],
        "eventType": "folderMetadataError",
        "event": "failed update folder path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update folder path error",
        "classDescription": "class contained all basic information/functinality of a failed update folder path error"
    }
