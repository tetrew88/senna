"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientLockedError
    target = NetworkClientTarget()
    mothers = (NetworkClientStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkClientStateError",
        "event": "network client locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of network client locked error",
        "classDescription": "class contained all basic information/functinality of a network client locked error"
    }
