"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationError
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationEvent, ClassError)
    defaultValues = {
        "eventType": "personAuthorizationError",
        "event": "person authorization error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization error",
        "classDescription": "class contained all basic information/functinality of all person authorization error of the core"
    }
