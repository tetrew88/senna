"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.failedLoadFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadFolder
    target = FolderTarget()
    mothers = (FolderStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "folderStorageError",
        "event": "failed load folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load folder error",
        "classDescription": "class contained all basic information/functinality of a failed load folder error"
    }
