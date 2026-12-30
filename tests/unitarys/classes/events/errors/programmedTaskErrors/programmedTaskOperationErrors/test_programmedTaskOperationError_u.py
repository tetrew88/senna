"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.programmedTaskOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskOperationError
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskOperationEvent, ProgrammedTaskError)
    defaultValues = {
        "programmedTaskOperation": "",
        "eventType": "programmedTaskOperationError",
        "event": "programmed task operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task operation error",
        "classDescription": "class contained all basic information/functinality of all programmed task operation error of the core"
    }
