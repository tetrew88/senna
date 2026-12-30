"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorTagsErrors.failedRemoveExteriorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveExteriorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveExteriorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveExteriorTag
    target = ExteriorTarget()
    mothers = (FailedRemovePlaceTag, ExteriorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "exteriorTagsError",
        "event": "failed remove exterior tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove exterior tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove exterior tag error"
    }