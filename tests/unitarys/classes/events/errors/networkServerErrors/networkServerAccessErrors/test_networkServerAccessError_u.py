"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAccessErrors.networkServerAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerAccessError
    target = NetworkServerTarget()
    mothers = (ClassAccessError, NetworkServerError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "networkServerAccessError",
        "event": "network server access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of network server access error",
        "classDescription": "class contained all basic information/functinality of all network server access error of the core"
    }
