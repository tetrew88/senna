"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorTagsErrors.failedUpdateExteriorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExteriorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExteriorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExteriorTags
    target = ExteriorTarget()
    mothers = (FailedUpdatePlaceTags, ExteriorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "exteriorTagsError",
        "event": "failed update exterior tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update exterior tags error",
        "classDescription": "class contained all basic information/functinality of a failed update exterior tags error"
    }