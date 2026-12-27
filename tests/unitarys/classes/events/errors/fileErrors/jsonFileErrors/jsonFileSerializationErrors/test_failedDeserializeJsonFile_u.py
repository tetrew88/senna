"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileSerializationErrors.failedDeserializeJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeJsonFile
    target = JsonFileTarget()
    mothers = (FailedDeserializeFile, JsonFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonFileSerializationError",
        "event": "failed deserialize json file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize json file error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize json file error"
    }
