"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerNotConform
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassNotConform, ProgrammedTaskManagerError)
    defaultValues = {
        "eventType": "programmedTaskManagerError",
        "event": "programmed task manager not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of programmed task manager not conform error",
        "classDescription": "class contained all basic information/functinality of a programmed task manager not conform error"
    }
