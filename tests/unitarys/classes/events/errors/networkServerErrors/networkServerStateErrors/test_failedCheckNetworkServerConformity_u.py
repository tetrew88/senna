"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedCheckNetworkServerConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckNetworkServerConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNetworkServerConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckNetworkServerConformity
    target = NetworkServerTarget()
    mothers = (NetworkServerStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkServerStateError",
        "event": "failed check network server conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check network server conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check network server conformity error"
    }
