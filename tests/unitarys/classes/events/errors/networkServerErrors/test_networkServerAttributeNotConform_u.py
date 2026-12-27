"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerAttributeNotConform
    target = NetworkServerTarget()
    mothers = (ClassAttributeNotConform, NetworkServerError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "networkServerError",
        "event": "network server attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of network server attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a network server attribute not conform error"
    }
