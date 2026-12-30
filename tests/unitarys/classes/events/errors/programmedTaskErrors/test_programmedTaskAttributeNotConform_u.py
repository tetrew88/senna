"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskAttributeNotConform
    target = ProgrammedTaskTarget()
    mothers = (ClassAttributeNotConform, ProgrammedTaskError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "programmedTaskError",
        "event": "programmed task attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of programmed task attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a programmed task attribute not conform error"
    }
