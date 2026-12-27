"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.networkServerExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerExpiredError
    target = NetworkServerTarget()
    mothers = (NetworkServerLifeCycleError,)
    defaultValues = {
        "eventType": "networkServerLifeCycleError",
        "event": "network server expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of network server expired error",
        "classDescription": "class contained all basic information/functinality of a network server expired error"
    }
