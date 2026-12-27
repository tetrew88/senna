"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientAttributeNotConform
    target = ServerClientTarget()
    mothers = (ClassAttributeNotConform, ServerClientError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "serverClientError",
        "event": "server client attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of server client attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a server client attribute not conform error"
    }
