"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.programmedTaskNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskNotFound
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskOperationError,)
    defaultValues = {
        "programmedTaskOperation": "search",
        "eventType": "programmedTaskOperationError",
        "event": "programmed task not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of programmed task not found error",
        "classDescription": "class contained all basic information/functinality of a programmed task not found error"
    }
