"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorNotConform
    target = NetworkMonitorTarget()
    mothers = (MonitorNotConform, NetworkMonitorError)
    defaultValues = {
        "eventType": "networkMonitorError",
        "event": "network monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of network monitor not conform error",
        "classDescription": "class contained all basic information/functinality of a network monitor not conform error"
    }
