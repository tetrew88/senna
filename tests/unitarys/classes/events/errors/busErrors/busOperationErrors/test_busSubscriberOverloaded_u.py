"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.busSubscriberOverloaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_busSubscriberOverloaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusSubscriberOverloaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusSubscriberOverloaded
    target = BusTarget()
    mothers = (BusOperationError,)
    defaultValues = {
        "busSubscriberName": "",
        "busAction": "receive",
        "eventType": "busOperationError",
        "event": "bus subscriber overloaded",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bus subscriber overloaded error",
        "classDescription": "class contained all basic information/functinality of a bus subscriber overloaded error"
    }
