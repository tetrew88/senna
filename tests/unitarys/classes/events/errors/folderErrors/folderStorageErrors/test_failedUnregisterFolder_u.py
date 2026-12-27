"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.failedUnregisterFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterFolder
    target = FolderTarget()
    mothers = (FolderStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "folderStorageError",
        "event": "failed unregister folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister folder error",
        "classDescription": "class contained all basic information/functinality of a failed unregister folder error"
    }
