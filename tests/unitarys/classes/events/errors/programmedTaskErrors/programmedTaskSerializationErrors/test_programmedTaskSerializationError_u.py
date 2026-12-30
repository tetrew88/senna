"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskSerializationErrors.programmedTaskSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskSerializationError
    target = ProgrammedTaskTarget()
    mothers = (ClassSerializationError, ProgrammedTaskError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskSerializationError",
        "event": "programmed task serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task serialization error",
        "classDescription": "class contained all basic information/functinality of all programmed task serialization error of the core"
    }
