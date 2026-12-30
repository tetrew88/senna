"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileTagsErrors.domicileTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileTagsError
    target = DomicileTarget()
    mothers = (ClassTagsError, DomicileError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "domicileTagsError",
        "event": "domicile tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of domicile tags error",
        "classDescription": "class contained all basic information/functinality of all domicile tags error of the core"
    }