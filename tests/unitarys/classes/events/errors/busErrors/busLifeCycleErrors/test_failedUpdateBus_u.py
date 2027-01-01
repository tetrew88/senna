"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedUpdateBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBus
    target = BusTarget()
    mothers = (BusLifeCycleError,)
    defaultValues = {
        "eventType": "busLifeCycleError",
        "event": "failed update bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bus error",
        "classDescription": "class contained all basic information/functinality of a failed update bus error"
    }
