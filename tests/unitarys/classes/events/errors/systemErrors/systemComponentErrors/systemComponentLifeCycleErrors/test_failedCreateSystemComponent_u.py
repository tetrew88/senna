"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedCreateSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleError,)
    defaultValues = {
        "eventType": "systemComponentLifeCycleError",
        "event": "failed create system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create system component error",
        "classDescription": "class contained all basic information/functinality of a failed create system component error"
    }
