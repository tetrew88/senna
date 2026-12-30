"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileTagsErrors.failedAddDomicileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddDomicileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddDomicileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddDomicileTag
    target = DomicileTarget()
    mothers = (DomicileTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "domicileTagsError",
        "event": "failed add domicile tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add domicile tag error",
        "classDescription": "class contained all basic information/functinality of a failed add domicile tag error"
    }