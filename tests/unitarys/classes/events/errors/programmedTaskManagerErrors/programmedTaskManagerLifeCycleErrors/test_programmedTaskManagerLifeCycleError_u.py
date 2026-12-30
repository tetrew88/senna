"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.programmedTaskManagerLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerLifeCycleError
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassLifeCycleError, ProgrammedTaskManagerError)
    defaultValues = {
        "eventType": "programmedTaskManagerLifeCycleError",
        "event": "programmed task manager life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task manager life cycle error",
        "classDescription": "class contained all basic information/functinality of all programmed task manager life cycle error of the core"
    }
