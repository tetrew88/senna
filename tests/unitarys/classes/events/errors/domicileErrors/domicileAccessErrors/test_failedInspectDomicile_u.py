"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.failedInspectDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectDomicile
    target = DomicileTarget()
    mothers = (DomicileAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "domicileAccessError",
        "event": "failed inspect domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect domicile error",
        "classDescription": "class contained all basic information/functinality of a failed inspect domicile error"
    }