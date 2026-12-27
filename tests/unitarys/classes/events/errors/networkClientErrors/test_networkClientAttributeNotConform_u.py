"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientAttributeNotConform
    target = NetworkClientTarget()
    mothers = (ClassAttributeNotConform, NetworkClientError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "networkClientError",
        "event": "network client attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of network client attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a network client attribute not conform error"
    }
