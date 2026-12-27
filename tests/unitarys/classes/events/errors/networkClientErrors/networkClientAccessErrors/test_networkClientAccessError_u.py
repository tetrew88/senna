"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.networkClientAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientAccessError
    target = NetworkClientTarget()
    mothers = (ClassAccessError, NetworkClientError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "networkClientAccessError",
        "event": "network client access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of network client access error",
        "classDescription": "class contained all basic information/functinality of all network client access error of the core"
    }
