"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.failedSaveFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveFolder
    target = FolderTarget()
    mothers = (FolderStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "folderStorageError",
        "event": "failed save folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save folder error",
        "classDescription": "class contained all basic information/functinality of a failed save folder error"
    }
