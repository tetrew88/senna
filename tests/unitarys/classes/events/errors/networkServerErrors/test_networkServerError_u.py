"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerError
    target = NetworkServerTarget()
    mothers = (NetworkServerEvent, ClassError)
    defaultValues = {
        "eventType": "networkServerError",
        "event": "network server error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server error",
        "classDescription": "class contained all basic information/functinality of all network server error of the core"
    }
