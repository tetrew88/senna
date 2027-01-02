"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessTagsErrors.personAccessTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessTagsError
    target = PersonAccessTarget()
    mothers = (ClassTagsError, PersonAccessError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "personAccessTagsError",
        "event": "person access tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person access tags error",
        "classDescription": "class contained all basic information/functinality of all person access tags error of the core"
    }
