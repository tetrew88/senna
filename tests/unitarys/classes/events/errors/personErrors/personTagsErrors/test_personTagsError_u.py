"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personTagsErrors.personTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonTagsError
    target = PersonTarget()
    mothers = (ClassTagsError, PersonError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "personTagsError",
        "event": "person tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person tags error",
        "classDescription": "class contained all basic information/functinality of all person tags error of the core"
    }
