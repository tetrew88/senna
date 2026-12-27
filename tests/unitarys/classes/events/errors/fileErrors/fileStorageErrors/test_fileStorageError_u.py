"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.fileStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileStorageError
    target = FileTarget()
    mothers = (ClassStorageError, FileError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "fileStorageError",
        "event": "file storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of file storage error",
        "classDescription": "class contained all basic information/functinality of all file storage error of the core"
    }
