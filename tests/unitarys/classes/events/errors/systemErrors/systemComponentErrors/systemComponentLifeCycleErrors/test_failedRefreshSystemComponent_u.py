"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedRefreshSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRefreshSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRefreshSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRefreshSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleError,)
    defaultValues = {
        "eventType": "systemComponentLifeCycleError",
        "event": "failed refresh system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed refresh system component error",
        "classDescription": "class contained all basic information/functinality of a failed refresh system component error"
    }
