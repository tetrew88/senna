"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileTagsErrors.failedUpdateDomicileTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateDomicileTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateDomicileTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateDomicileTags
    target = DomicileTarget()
    mothers = (DomicileTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "domicileTagsError",
        "event": "failed update domicile tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update domicile tags error",
        "classDescription": "class contained all basic information/functinality of a failed update domicile tags error"
    }