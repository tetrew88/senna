"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerSerializationErrors.failedSerializeProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskManagerSerializationError",
        "event": "failed serialize programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed serialize programmed task manager error"
    }
