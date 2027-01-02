"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.personAccessLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessLifeCycleError
    target = PersonAccessTarget()
    mothers = (ClassLifeCycleError, PersonAccessError)
    defaultValues = {
        "eventType": "personAccessLifeCycleError",
        "event": "person access life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person access life cycle error",
        "classDescription": "class contained all basic information/functinality of all person access life cycle error of the core"
    }
