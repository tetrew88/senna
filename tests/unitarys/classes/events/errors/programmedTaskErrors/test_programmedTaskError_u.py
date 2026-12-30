"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskError
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskEvent, ClassError)
    defaultValues = {
        "eventType": "programmedTaskError",
        "event": "programmed task error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task error",
        "classDescription": "class contained all basic information/functinality of all programmed task error of the core"
    }
