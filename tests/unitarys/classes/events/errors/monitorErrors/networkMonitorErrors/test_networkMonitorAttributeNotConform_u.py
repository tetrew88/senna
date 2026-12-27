"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorAttributeNotConform
    target = NetworkMonitorTarget()
    mothers = (MonitorAttributeNotConform, NetworkMonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "networkMonitorError",
        "event": "network monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of network monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a network monitor attribute not conform error"
    }
