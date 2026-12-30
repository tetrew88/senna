"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerSerializationErrors.failedDeserializeProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskManagerSerializationError",
        "event": "failed deserialize programmed task manager",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize programmed task manager error"
    }
