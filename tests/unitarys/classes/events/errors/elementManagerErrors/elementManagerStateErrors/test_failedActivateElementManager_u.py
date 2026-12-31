"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedActivateElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementManagerStateError",
        "event": "failed activate element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate element manager error",
        "classDescription": "class contained all basic information/functinality of a failed activate element manager error"
    }