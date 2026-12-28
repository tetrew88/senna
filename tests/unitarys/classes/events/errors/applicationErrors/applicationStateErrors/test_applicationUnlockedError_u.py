"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationUnlockedError
    target = ApplicationTarget()
    mothers = (ApplicationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationStateError",
        "event": "application unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of application unlocked error",
        "classDescription": "class contained all basic information/functinality of an application unlocked error"
    }
