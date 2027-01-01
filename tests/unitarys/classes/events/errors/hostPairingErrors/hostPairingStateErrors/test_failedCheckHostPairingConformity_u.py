"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedCheckHostPairingConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckHostPairingConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHostPairingConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckHostPairingConformity
    target = HostPairingTarget()
    mothers = (HostPairingStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostPairingStateError",
        "event": "failed check host pairing conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check host pairing conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check host pairing conformity error"
    }
