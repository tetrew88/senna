"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationInactiveError
    target = ApplicationTarget()
    mothers = (ApplicationStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationStateError",
        "event": "application inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of application inactive error",
        "classDescription": "class contained all basic information/functinality of an application inactive error"
    }
