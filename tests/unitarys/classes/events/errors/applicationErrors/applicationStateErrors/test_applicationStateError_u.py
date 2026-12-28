"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationStateError
    target = ApplicationTarget()
    mothers = (ClassStateError, ApplicationError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "applicationStateError",
        "event": "application state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application state error",
        "classDescription": "class contained all basic information/functinality of all application state error of the core"
    }
