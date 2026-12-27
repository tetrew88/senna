"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAccessErrors.networkServerAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerAccessDenied
    target = NetworkServerTarget()
    mothers = (NetworkServerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "networkServerAccessError",
        "event": "network server access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of network server access denied error",
        "classDescription": "class contained all basic information/functinality of a network server access denied error"
    }
