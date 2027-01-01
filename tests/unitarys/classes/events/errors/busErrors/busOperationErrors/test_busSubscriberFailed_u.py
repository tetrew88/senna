"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.busSubscriberFailed import *
from tests.commons.commonTargetEventTests_u import *

class Test_busSubscriberFailed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusSubscriberFailed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusSubscriberFailed
    target = BusTarget()
    mothers = (BusOperationError,)
    defaultValues = {
        "busSubscriberName": "",
        "busAction": "handle",
        "eventType": "busOperationError",
        "event": "bus subscriber failed",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bus subscriber failed error",
        "classDescription": "class contained all basic information/functinality of a bus subscriber failed error"
    }
