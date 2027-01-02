"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedUnlockPerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockPerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockPerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockPerson
    target = PersonTarget()
    mothers = (PersonStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personStateError",
        "event": "failed unlock person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock person error",
        "classDescription": "class contained all basic information/functinality of a failed unlock person error"
    }
