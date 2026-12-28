"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedCreateApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateApplication
    target = ApplicationTarget()
    mothers = (ApplicationLifeCycleError,)
    defaultValues = {
        "eventType": "applicationLifeCycleError",
        "event": "failed create application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create application error",
        "classDescription": "class contained all basic information/functinality of a failed create application error"
    }
