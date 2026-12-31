"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedChangeElementManagerState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeElementManagerState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeElementManagerState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeElementManagerState
    target = ElementManagerTarget()
    mothers = (ElementManagerStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "elementManagerStateError",
        "event": "failed change element manager state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change element manager state error",
        "classDescription": "class contained all basic information/functinality of a failed change element manager state error"
    }