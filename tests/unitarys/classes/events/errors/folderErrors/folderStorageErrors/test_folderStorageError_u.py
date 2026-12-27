"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.folderStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderStorageError
    target = FolderTarget()
    mothers = (ClassStorageError, FolderError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "folderStorageError",
        "event": "folder storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of folder storage error",
        "classDescription": "class contained all basic information/functinality of all folder storage error of the core"
    }
