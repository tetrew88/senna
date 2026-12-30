"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerTagsErrors.programmedTaskManagerTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerTagsError
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassTagsError, ProgrammedTaskManagerError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "programmedTaskManagerTagsError",
        "event": "programmed task manager tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task manager tags error",
        "classDescription": "class contained all basic information/functinality of all programmed task manager tags error of the core"
    }
