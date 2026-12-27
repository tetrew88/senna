"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerNotConform
    target = NetworkServerTarget()
    mothers = (ClassNotConform, NetworkServerError)
    defaultValues = {
        "eventType": "networkServerError",
        "event": "network server not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of network server not conform error",
        "classDescription": "class contained all basic information/functinality of a network server not conform error"
    }
