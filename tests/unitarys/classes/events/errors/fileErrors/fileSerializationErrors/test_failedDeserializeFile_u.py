"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileSerializationErrors.failedDeserializeFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeFile
    target = FileTarget()
    mothers = (FileSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "fileSerializationError",
        "event": "failed deserialize file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize file error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize file error"
    }
