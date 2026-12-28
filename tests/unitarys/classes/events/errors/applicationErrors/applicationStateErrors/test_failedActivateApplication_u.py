"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedActivateApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateApplication
    target = ApplicationTarget()
    mothers = (ApplicationStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationStateError",
        "event": "failed activate application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate application error",
        "classDescription": "class contained all basic information/functinality of a failed activate application error"
    }
