"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileSerializationErrors.fileSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileSerializationError
    target = FileTarget()
    mothers = (ClassSerializationError, FileError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "fileSerializationError",
        "event": "file serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of file serialization error",
        "classDescription": "class contained all basic information/functinality of all file serialization error of the core"
    }
