"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedCloneSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleError,)
    defaultValues = {
        "eventType": "systemComponentLifeCycleError",
        "event": "failed clone system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone system component error",
        "classDescription": "class contained all basic information/functinality of a failed clone system component error"
    }
