"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileTagsErrors.failedRemoveDomicileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveDomicileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveDomicileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveDomicileTag
    target = DomicileTarget()
    mothers = (DomicileTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "domicileTagsError",
        "event": "failed remove domicile tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove domicile tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove domicile tag error"
    }