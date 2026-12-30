"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedCheckDomicileMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckDomicileMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckDomicileMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckDomicileMonitorConformity
    target = DomicileMonitorTarget()
    mothers = (FailedCheckMonitorConformity, DomicileMonitorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileMonitorStateError",
        "event": "failed check domicile monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check domicile monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check domicile monitor conformity error"
    }