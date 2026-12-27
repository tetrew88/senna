"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.systemComponentTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentTagsError
    target = SystemComponentTarget()
    mothers = (ClassTagsError, SystemComponentError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "systemComponentTagsError",
        "event": "system component tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system component tags error",
        "classDescription": "class contained all basic information/functinality of all system component tags error of the core"
    }
