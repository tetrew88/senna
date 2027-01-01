"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busTagsErrors.busTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusTagsError
    target = BusTarget()
    mothers = (ClassTagsError, BusError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "busTagsError",
        "event": "bus tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bus tags error",
        "classDescription": "class contained all basic information/functinality of all bus tags error of the core"
    }
