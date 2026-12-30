"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.programmedTaskActionNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskActionNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskActionNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskActionNotFound
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskOperationError,)
    defaultValues = {
        "programmedTaskOperation": "start",
        "eventType": "programmedTaskOperationError",
        "event": "programmed task action not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of programmed task action not found error",
        "classDescription": "class contained all basic information/functinality of a programmed task action not found error"
    }
