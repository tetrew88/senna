"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedChangeElementManagerPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeElementManagerPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeElementManagerPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeElementManagerPriority
    target = ElementManagerTarget()
    mothers = (ElementManagerStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "elementManagerStateError",
        "event": "failed change element manager priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change element manager priority error",
        "classDescription": "class contained all basic information/functinality of a failed change element manager priority error"
    }