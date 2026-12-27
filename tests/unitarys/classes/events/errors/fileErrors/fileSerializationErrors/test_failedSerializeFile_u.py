"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileSerializationErrors.failedSerializeFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeFile
    target = FileTarget()
    mothers = (FileSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "fileSerializationError",
        "event": "failed serialize file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize file error",
        "classDescription": "class contained all basic information/functinality of a failed serialize file error"
    }
