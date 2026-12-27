"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientReadOnlyError
    target = NetworkClientTarget()
    mothers = (NetworkClientStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkClientStateError",
        "event": "network client read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of network client read only error",
        "classDescription": "class contained all basic information/functinality of a network client read only error"
    }
