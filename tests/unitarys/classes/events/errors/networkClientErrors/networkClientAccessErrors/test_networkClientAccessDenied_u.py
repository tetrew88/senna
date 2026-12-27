"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.networkClientAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientAccessDenied
    target = NetworkClientTarget()
    mothers = (NetworkClientAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "networkClientAccessError",
        "event": "network client access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of network client access denied error",
        "classDescription": "class contained all basic information/functinality of a network client access denied error"
    }
