"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.failedAddBusSubscriber import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddBusSubscriber_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddBusSubscriber

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddBusSubscriber
    target = BusTarget()
    mothers = (BusOperationError,)
    defaultValues = {
        "busSubscriberName": "",
        "busAction": "subscribe",
        "eventType": "busOperationError",
        "event": "failed add bus subscriber",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add bus subscriber error",
        "classDescription": "class contained all basic information/functinality of a failed add bus subscriber error"
    }
