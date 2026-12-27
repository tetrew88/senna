"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedCheckHostConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckHostConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHostConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckHostConformity
    target = HostTarget()
    mothers = (HostStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostStateError",
        "event": "failed check host conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check host conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check host conformity error"
    }
