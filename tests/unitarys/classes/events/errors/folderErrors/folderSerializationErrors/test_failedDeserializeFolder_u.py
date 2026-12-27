"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderSerializationErrors.failedDeserializeFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeFolder
    target = FolderTarget()
    mothers = (FolderSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "folderSerializationError",
        "event": "failed deserialize folder",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize folder error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize folder error"
    }
