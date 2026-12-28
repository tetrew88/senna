"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationPriorityError
    target = ApplicationTarget()
    mothers = (ApplicationStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "applicationStateError",
        "event": "application priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of application priority error",
        "classDescription": "class contained all basic information/functinality of an application priority error"
    }
