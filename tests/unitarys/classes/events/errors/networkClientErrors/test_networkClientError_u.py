"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientError
    target = NetworkClientTarget()
    mothers = (NetworkClientEvent, ClassError)
    defaultValues = {
        "eventType": "networkClientError",
        "event": "network client error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client error",
        "classDescription": "class contained all basic information/functinality of all network client error of the core"
    }
