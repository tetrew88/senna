"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedCheckServerClientConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckServerClientConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckServerClientConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckServerClientConformity
    target = ServerClientTarget()
    mothers = (ServerClientStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "serverClientStateError",
        "event": "failed check server client conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check server client conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check server client conformity error"
    }
