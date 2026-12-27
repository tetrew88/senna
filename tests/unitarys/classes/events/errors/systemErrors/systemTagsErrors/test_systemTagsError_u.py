"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.systemTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemTagsError
    target = SystemTarget()
    mothers = (ClassTagsError, SystemError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "systemTagsError",
        "event": "system tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system tags error",
        "classDescription": "class contained all basic information/functinality of all system tags error of the core"
    }
