"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.networkClientLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientLifeCycleError
    target = NetworkClientTarget()
    mothers = (ClassLifeCycleError, NetworkClientError)
    defaultValues = {
        "eventType": "networkClientLifeCycleError",
        "event": "network client life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network client life cycle error",
        "classDescription": "class contained all basic information/functinality of all network client life cycle error of the core"
    }
