"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskSerializationErrors.failedSerializeProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskSerializationError",
        "event": "failed serialize programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed serialize programmed task error"
    }
