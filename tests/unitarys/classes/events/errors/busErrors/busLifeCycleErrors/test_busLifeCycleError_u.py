"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.busLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusLifeCycleError
    target = BusTarget()
    mothers = (ClassLifeCycleError, BusError)
    defaultValues = {
        "eventType": "busLifeCycleError",
        "event": "bus life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bus life cycle error",
        "classDescription": "class contained all basic information/functinality of all bus life cycle error of the core"
    }
