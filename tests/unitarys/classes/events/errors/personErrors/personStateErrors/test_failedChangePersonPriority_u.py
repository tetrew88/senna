"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedChangePersonPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePersonPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePersonPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePersonPriority
    target = PersonTarget()
    mothers = (PersonStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "personStateError",
        "event": "failed change person priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change person priority error",
        "classDescription": "class contained all basic information/functinality of a failed change person priority error"
    }
