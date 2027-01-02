"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationTagsErrors.personAuthorizationTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationTagsError
    target = PersonAuthorizationTarget()
    mothers = (ClassTagsError, PersonAuthorizationError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "personAuthorizationTagsError",
        "event": "person authorization tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person authorization tags error",
        "classDescription": "class contained all basic information/functinality of all person authorization tags error of the core"
    }
