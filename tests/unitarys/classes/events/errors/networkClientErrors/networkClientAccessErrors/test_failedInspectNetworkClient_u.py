"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.failedInspectNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "networkClientAccessError",
        "event": "failed inspect network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect network client error",
        "classDescription": "class contained all basic information/functinality of a failed inspect network client error"
    }
