"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedCheckDomicileConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckDomicileConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckDomicileConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckDomicileConformity
    target = DomicileTarget()
    mothers = (DomicileStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileStateError",
        "event": "failed check domicile conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check domicile conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check domicile conformity error"
    }