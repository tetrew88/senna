"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedInitializeSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleError,)
    defaultValues = {
        "eventType": "systemComponentLifeCycleError",
        "event": "failed initialize system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize system component error",
        "classDescription": "class contained all basic information/functinality of a failed initialize system component error"
    }
