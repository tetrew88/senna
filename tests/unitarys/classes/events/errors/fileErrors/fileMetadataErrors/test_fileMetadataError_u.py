"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.fileMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileMetadataError
    target = FileTarget()
    mothers = (ClassMetadataError, FileError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "fileMetadataError",
        "event": "file metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of file metadata error",
        "classDescription": "class contained all basic information/functinality of all file metadata error of the core"
    }
