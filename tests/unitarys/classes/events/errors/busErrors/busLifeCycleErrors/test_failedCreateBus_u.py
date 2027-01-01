"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedCreateBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateBus
    target = BusTarget()
    mothers = (BusLifeCycleError,)
    defaultValues = {
        "eventType": "busLifeCycleError",
        "event": "failed create bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create bus error",
        "classDescription": "class contained all basic information/functinality of a failed create bus error"
    }
