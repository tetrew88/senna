"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedProcessNetworkClientMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedProcessNetworkClientMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedProcessNetworkClientMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedProcessNetworkClientMessage
    target = NetworkClientTarget()
    mothers = (NetworkClientOperationError,)
    defaultValues = {
        "networkClientAction": "process",
        "eventType": "networkClientOperationError",
        "event": "failed process network client message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed process network client message error",
        "classDescription": "class contained all basic information/functinality of a failed process network client message error"
    }
