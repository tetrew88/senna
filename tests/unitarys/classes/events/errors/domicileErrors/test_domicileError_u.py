"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileError
    target = DomicileTarget()
    mothers = (DomicileEvent, ClassError)
    defaultValues = {
        "eventType": "domicileError",
        "event": "domicile error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile error",
        "classDescription": "class contained all basic information/functinality of all domicile error of the core"
    }