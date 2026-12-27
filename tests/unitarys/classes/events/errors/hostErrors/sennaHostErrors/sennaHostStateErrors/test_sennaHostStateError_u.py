"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostStateError
    target = SennaHostTarget()
    mothers = (HostStateError, SennaHostError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "sennaHostStateError",
        "event": "senna host state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host state error",
        "classDescription": "class contained all basic information/functinality of all senna host state error of the core"
    }
