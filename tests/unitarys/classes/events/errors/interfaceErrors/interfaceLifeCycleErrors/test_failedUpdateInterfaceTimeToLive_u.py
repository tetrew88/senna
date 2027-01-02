"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedUpdateInterfaceTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateInterfaceTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateInterfaceTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateInterfaceTimeToLive
    target = InterfaceTarget()
    mothers = (InterfaceLifeCycleError,)
    defaultValues = {
        "eventType": "interfaceLifeCycleError",
        "event": "failed update interface time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update interface time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update interface time to live error"
    }
