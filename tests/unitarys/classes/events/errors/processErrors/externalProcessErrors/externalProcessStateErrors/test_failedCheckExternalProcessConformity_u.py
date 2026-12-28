"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedCheckExternalProcessConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckExternalProcessConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckExternalProcessConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckExternalProcessConformity
    target = ExternalProcessTarget()
    mothers = (FailedCheckProcessConformity, ExternalProcessStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalProcessStateError",
        "event": "failed check external process conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check external process conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check external process conformity error"
    }
