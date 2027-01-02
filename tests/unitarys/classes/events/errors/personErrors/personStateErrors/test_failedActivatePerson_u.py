"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedActivatePerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivatePerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivatePerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivatePerson
    target = PersonTarget()
    mothers = (PersonStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "personStateError",
        "event": "failed activate person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate person error",
        "classDescription": "class contained all basic information/functinality of a failed activate person error"
    }
