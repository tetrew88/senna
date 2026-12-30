"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerSerializationErrors.programmedTaskManagerSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerSerializationError
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassSerializationError, ProgrammedTaskManagerError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskManagerSerializationError",
        "event": "programmed task manager serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task manager serialization error",
        "classDescription": "class contained all basic information/functinality of all programmed task manager serialization error of the core"
    }
