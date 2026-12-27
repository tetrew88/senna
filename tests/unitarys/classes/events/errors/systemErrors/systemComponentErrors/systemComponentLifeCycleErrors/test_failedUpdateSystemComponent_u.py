"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedUpdateSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleError,)
    defaultValues = {
        "eventType": "systemComponentLifeCycleError",
        "event": "failed update system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system component error",
        "classDescription": "class contained all basic information/functinality of a failed update system component error"
    }
