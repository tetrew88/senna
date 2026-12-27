"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderSerializationErrors.failedSerializeFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeFolder
    target = FolderTarget()
    mothers = (FolderSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "folderSerializationError",
        "event": "failed serialize folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize folder error",
        "classDescription": "class contained all basic information/functinality of a failed serialize folder error"
    }
