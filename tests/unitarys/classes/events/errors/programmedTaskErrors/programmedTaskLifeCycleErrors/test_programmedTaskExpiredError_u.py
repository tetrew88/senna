"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.programmedTaskExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskExpiredError
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskLifeCycleError,)
    defaultValues = {
        "eventType": "programmedTaskLifeCycleError",
        "event": "programmed task expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of programmed task expired error",
        "classDescription": "class contained all basic information/functinality of a programmed task expired error"
    }
