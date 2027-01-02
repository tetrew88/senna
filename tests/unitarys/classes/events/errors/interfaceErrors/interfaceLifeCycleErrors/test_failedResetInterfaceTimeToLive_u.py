"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedResetInterfaceTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetInterfaceTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetInterfaceTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetInterfaceTimeToLive
    target = InterfaceTarget()
    mothers = (InterfaceLifeCycleError,)
    defaultValues = {
        "eventType": "interfaceLifeCycleError",
        "event": "failed reset interface time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset interface time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset interface time to live error"
    }
