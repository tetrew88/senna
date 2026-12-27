"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.failedRegisterFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterFolder
    target = FolderTarget()
    mothers = (FolderStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "folderStorageError",
        "event": "failed register folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register folder error",
        "classDescription": "class contained all basic information/functinality of a failed register folder error"
    }
