"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskNotConform
    target = ProgrammedTaskTarget()
    mothers = (ClassNotConform, ProgrammedTaskError)
    defaultValues = {
        "eventType": "programmedTaskError",
        "event": "programmed task not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of programmed task not conform error",
        "classDescription": "class contained all basic information/functinality of a programmed task not conform error"
    }
