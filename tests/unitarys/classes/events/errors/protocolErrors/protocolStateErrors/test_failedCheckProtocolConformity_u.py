"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedCheckProtocolConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProtocolConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProtocolConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProtocolConformity
    target = ProtocolTarget()
    mothers = (ProtocolStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolStateError",
        "event": "failed check protocol conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check protocol conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check protocol conformity error"
    }