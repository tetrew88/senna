"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedCheckExternalHostConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckExternalHostConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckExternalHostConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckExternalHostConformity
    target = ExternalHostTarget()
    mothers = (FailedCheckHostConformity, ExternalHostStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalHostStateError",
        "event": "failed check external host conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check external host conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check external host conformity error"
    }
