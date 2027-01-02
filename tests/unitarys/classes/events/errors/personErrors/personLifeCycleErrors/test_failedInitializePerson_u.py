"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedInitializePerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializePerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializePerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializePerson
    target = PersonTarget()
    mothers = (PersonLifeCycleError,)
    defaultValues = {
        "eventType": "personLifeCycleError",
        "event": "failed initialize person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize person error",
        "classDescription": "class contained all basic information/functinality of a failed initialize person error"
    }
