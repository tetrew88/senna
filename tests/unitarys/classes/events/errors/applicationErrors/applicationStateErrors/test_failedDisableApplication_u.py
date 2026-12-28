"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedDisableApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableApplication
    target = ApplicationTarget()
    mothers = (ApplicationStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "applicationStateError",
        "event": "failed disable application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable application error",
        "classDescription": "class contained all basic information/functinality of a failed disable application error"
    }
