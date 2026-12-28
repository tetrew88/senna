"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedUpdateApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateApplication
    target = ApplicationTarget()
    mothers = (ApplicationLifeCycleError,)
    defaultValues = {
        "eventType": "applicationLifeCycleError",
        "event": "failed update application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update application error",
        "classDescription": "class contained all basic information/functinality of a failed update application error"
    }
