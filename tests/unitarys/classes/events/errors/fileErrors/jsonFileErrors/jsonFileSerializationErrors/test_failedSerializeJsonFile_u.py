"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileSerializationErrors.failedSerializeJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeJsonFile
    target = JsonFileTarget()
    mothers = (FailedSerializeFile, JsonFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonFileSerializationError",
        "event": "failed serialize json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize json file error",
        "classDescription": "class contained all basic information/functinality of a failed serialize json file error"
    }
