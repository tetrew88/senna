"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientNotConform
    target = NetworkClientTarget()
    mothers = (ClassNotConform, NetworkClientError)
    defaultValues = {
        "eventType": "networkClientError",
        "event": "network client not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of network client not conform error",
        "classDescription": "class contained all basic information/functinality of a network client not conform error"
    }
