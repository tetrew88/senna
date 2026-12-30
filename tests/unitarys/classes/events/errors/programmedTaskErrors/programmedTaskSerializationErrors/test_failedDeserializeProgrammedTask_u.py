"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskSerializationErrors.failedDeserializeProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskSerializationError",
        "event": "failed deserialize programmed task",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize programmed task error"
    }
