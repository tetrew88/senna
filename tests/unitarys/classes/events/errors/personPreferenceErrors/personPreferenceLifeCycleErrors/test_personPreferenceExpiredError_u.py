"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.personPreferenceExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceExpiredError
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceLifeCycleError,)
    defaultValues = {
        "eventType": "personPreferenceLifeCycleError",
        "event": "person preference expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of person preference expired error",
        "classDescription": "class contained all basic information/functinality of a person preference expired error"
    }
