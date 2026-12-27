"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.classTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassTagsError
    target = MainClassTarget()
    mothers = (ClassTagsEvent, ClassError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "classTagsError",
        "event": "class tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of class tags error",
        "classDescription": "class contained all basic information/functinality of all class tags error of the core"
    }
