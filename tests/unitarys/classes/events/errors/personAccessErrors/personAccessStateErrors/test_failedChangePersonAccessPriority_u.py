"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedChangePersonAccessPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePersonAccessPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePersonAccessPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePersonAccessPriority
    target = PersonAccessTarget()
    mothers = (PersonAccessStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "personAccessStateError",
        "event": "failed change person access priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change person access priority error",
        "classDescription": "class contained all basic information/functinality of a failed change person access priority error"
    }
