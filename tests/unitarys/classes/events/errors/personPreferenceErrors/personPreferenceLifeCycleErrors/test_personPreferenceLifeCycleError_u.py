"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.personPreferenceLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceLifeCycleError
    target = PersonPreferenceTarget()
    mothers = (ClassLifeCycleError, PersonPreferenceError)
    defaultValues = {
        "eventType": "personPreferenceLifeCycleError",
        "event": "person preference life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person preference life cycle error",
        "classDescription": "class contained all basic information/functinality of all person preference life cycle error of the core"
    }
