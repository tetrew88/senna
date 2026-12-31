"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedDisableElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "elementManagerStateError",
        "event": "failed disable element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable element manager error",
        "classDescription": "class contained all basic information/functinality of a failed disable element manager error"
    }