"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.operatingSystemTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemTagsError
    target = OperatingSystemTarget()
    mothers = (SystemComponentTagsError, OperatingSystemError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "operatingSystemTagsError",
        "event": "operating system tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of operating system tags error",
        "classDescription": "class contained all basic information/functinality of an operating system tags error"
    }
