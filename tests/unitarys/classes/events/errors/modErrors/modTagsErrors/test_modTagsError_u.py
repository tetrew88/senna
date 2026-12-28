"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modTagsErrors.modTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModTagsError
    target = ModTarget()
    mothers = (ClassTagsError, ModError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "modTagsError",
        "event": "mod tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of mod tags error",
        "classDescription": "class contained all basic information/functinality of all mod tags error of the core"
    }
