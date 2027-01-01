"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedCloneBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneBus
    target = BusTarget()
    mothers = (BusLifeCycleError,)
    defaultValues = {
        "eventType": "busLifeCycleError",
        "event": "failed clone bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone bus error",
        "classDescription": "class contained all basic information/functinality of a failed clone bus error"
    }
