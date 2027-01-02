"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.personLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonLifeCycleError
    target = PersonTarget()
    mothers = (ClassLifeCycleError, PersonError)
    defaultValues = {
        "eventType": "personLifeCycleError",
        "event": "person life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person life cycle error",
        "classDescription": "class contained all basic information/functinality of all person life cycle error of the core"
    }
