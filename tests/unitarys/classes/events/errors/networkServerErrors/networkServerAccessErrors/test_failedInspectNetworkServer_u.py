"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAccessErrors.failedInspectNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "networkServerAccessError",
        "event": "failed inspect network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect network server error",
        "classDescription": "class contained all basic information/functinality of a failed inspect network server error"
    }
