"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedDisablePerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisablePerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisablePerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisablePerson
    target = PersonTarget()
    mothers = (PersonStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "personStateError",
        "event": "failed disable person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable person error",
        "classDescription": "class contained all basic information/functinality of a failed disable person error"
    }
