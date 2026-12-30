"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorTagsErrors.exteriorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorTagsError
    target = ExteriorTarget()
    mothers = (PlaceTagsError, ExteriorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "exteriorTagsError",
        "event": "exterior tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of exterior tags error",
        "classDescription": "class contained all basic information/functinality of all exterior tags error of the core"
    }