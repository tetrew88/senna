"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedCheckNetworkMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckNetworkMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNetworkMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckNetworkMonitorConformity
    target = NetworkMonitorTarget()
    mothers = (FailedCheckMonitorConformity, NetworkMonitorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkMonitorStateError",
        "event": "failed check network monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check network monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check network monitor conformity error"
    }
