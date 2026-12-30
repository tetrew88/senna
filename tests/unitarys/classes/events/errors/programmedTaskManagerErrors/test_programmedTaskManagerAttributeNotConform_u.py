"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerAttributeNotConform
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassAttributeNotConform, ProgrammedTaskManagerError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "programmedTaskManagerError",
        "event": "programmed task manager attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of programmed task manager attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a programmed task manager attribute not conform error"
    }
