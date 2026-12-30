"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerError
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerEvent, ClassError)
    defaultValues = {
        "eventType": "programmedTaskManagerError",
        "event": "programmed task manager error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager error",
        "classDescription": "class contained all basic information/functinality of all programmed task manager error of the core"
    }
