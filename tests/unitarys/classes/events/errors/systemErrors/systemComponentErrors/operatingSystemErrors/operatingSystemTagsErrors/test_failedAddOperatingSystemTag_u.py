"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.failedAddOperatingSystemTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddOperatingSystemTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddOperatingSystemTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddOperatingSystemTag
    target = OperatingSystemTarget()
    mothers = (FailedAddSystemComponentTag, OperatingSystemTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "operatingSystemTagsError",
        "event": "failed add operating system tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add operating system tag error",
        "classDescription": "class contained all basic information/functinality of a failed add operating system tag error"
    }
