"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.networkServerLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerLifeCycleError
    target = NetworkServerTarget()
    mothers = (ClassLifeCycleError, NetworkServerError)
    defaultValues = {
        "eventType": "networkServerLifeCycleError",
        "event": "network server life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network server life cycle error",
        "classDescription": "class contained all basic information/functinality of all network server life cycle error of the core"
    }
