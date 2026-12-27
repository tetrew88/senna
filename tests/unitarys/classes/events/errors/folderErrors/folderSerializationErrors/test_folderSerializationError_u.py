"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderSerializationErrors.folderSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderSerializationError
    target = FolderTarget()
    mothers = (ClassSerializationError, FolderError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "folderSerializationError",
        "event": "folder serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of folder serialization error",
        "classDescription": "class contained all basic information/functinality of all folder serialization error of the core"
    }
