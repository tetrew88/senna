"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskTagsErrors.programmedTaskTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskTagsError
    target = ProgrammedTaskTarget()
    mothers = (ClassTagsError, ProgrammedTaskError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "programmedTaskTagsError",
        "event": "programmed task tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task tags error",
        "classDescription": "class contained all basic information/functinality of all programmed task tags error of the core"
    }
