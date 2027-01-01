"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedInitializeBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeBus
    target = BusTarget()
    mothers = (BusLifeCycleError,)
    defaultValues = {
        "eventType": "busLifeCycleError",
        "event": "failed initialize bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize bus error",
        "classDescription": "class contained all basic information/functinality of a failed initialize bus error"
    }
