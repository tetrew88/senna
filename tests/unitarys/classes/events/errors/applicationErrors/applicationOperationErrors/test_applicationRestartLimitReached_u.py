"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationRestartLimitReached import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationRestartLimitReached_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationRestartLimitReached

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationRestartLimitReached
    target = ApplicationTarget()
    mothers = (ApplicationOperationError,)
    defaultValues = {
        "restartCount": 0,
        "restartPeriod": 0.0,
        "applicationAction": "restart",
        "eventType": "applicationOperationError",
        "event": "application restart limit reached",
        "eventCode": 500,
        "eventLevel": 3,
        "description": "instance of application restart limit reached error",
        "classDescription": "class contained all basic information/functinality of an application restart limit reached error"
    }
