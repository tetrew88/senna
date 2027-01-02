"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.personAuthorizationLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationLifeCycleError
    target = PersonAuthorizationTarget()
    mothers = (ClassLifeCycleError, PersonAuthorizationError)
    defaultValues = {
        "eventType": "personAuthorizationLifeCycleError",
        "event": "person authorization life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person authorization life cycle error",
        "classDescription": "class contained all basic information/functinality of all person authorization life cycle error of the core"
    }
