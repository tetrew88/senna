"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedInitializeApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeApplication
    target = ApplicationTarget()
    mothers = (ApplicationLifeCycleError,)
    defaultValues = {
        "eventType": "applicationLifeCycleError",
        "event": "failed initialize application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize application error",
        "classDescription": "class contained all basic information/functinality of a failed initialize application error"
    }
