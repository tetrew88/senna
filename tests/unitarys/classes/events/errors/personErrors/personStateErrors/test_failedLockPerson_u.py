"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedLockPerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockPerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockPerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockPerson
    target = PersonTarget()
    mothers = (PersonStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "personStateError",
        "event": "failed lock person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock person error",
        "classDescription": "class contained all basic information/functinality of a failed lock person error"
    }
