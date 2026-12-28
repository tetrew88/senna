"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedCloneApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneApplication
    target = ApplicationTarget()
    mothers = (ApplicationLifeCycleError,)
    defaultValues = {
        "eventType": "applicationLifeCycleError",
        "event": "failed clone application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone application error",
        "classDescription": "class contained all basic information/functinality of a failed clone application error"
    }
