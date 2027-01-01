"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.failedRemoveBusSubscriber import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveBusSubscriber_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveBusSubscriber

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveBusSubscriber
    target = BusTarget()
    mothers = (BusOperationError,)
    defaultValues = {
        "busSubscriberName": "",
        "busAction": "unsubscribe",
        "eventType": "busOperationError",
        "event": "failed remove bus subscriber",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove bus subscriber error",
        "classDescription": "class contained all basic information/functinality of a failed remove bus subscriber error"
    }
