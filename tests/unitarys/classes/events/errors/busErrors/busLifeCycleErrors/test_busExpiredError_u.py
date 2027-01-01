"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.busExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusExpiredError
    target = BusTarget()
    mothers = (BusLifeCycleError,)
    defaultValues = {
        "eventType": "busLifeCycleError",
        "event": "bus expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of bus expired error",
        "classDescription": "class contained all basic information/functinality of a bus expired error"
    }
