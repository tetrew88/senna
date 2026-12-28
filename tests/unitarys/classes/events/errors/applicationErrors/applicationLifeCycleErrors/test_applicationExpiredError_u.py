"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.applicationExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationExpiredError
    target = ApplicationTarget()
    mothers = (ApplicationLifeCycleError,)
    defaultValues = {
        "eventType": "applicationLifeCycleError",
        "event": "application expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of application expired error",
        "classDescription": "class contained all basic information/functinality of an application expired error"
    }
