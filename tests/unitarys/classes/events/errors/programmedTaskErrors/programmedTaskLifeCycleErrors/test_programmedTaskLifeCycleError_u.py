"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.programmedTaskLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskLifeCycleError
    target = ProgrammedTaskTarget()
    mothers = (ClassLifeCycleError, ProgrammedTaskError)
    defaultValues = {
        "eventType": "programmedTaskLifeCycleError",
        "event": "programmed task life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task life cycle error",
        "classDescription": "class contained all basic information/functinality of all programmed task life cycle error of the core"
    }
