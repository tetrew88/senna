"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.networkClientExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientExpiredError
    target = NetworkClientTarget()
    mothers = (NetworkClientLifeCycleError,)
    defaultValues = {
        "eventType": "networkClientLifeCycleError",
        "event": "network client expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of network client expired error",
        "classDescription": "class contained all basic information/functinality of a network client expired error"
    }
