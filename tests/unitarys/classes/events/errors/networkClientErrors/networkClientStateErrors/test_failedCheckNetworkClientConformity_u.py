"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedCheckNetworkClientConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckNetworkClientConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNetworkClientConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckNetworkClientConformity
    target = NetworkClientTarget()
    mothers = (NetworkClientStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkClientStateError",
        "event": "failed check network client conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check network client conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check network client conformity error"
    }
