"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.failedRemoveOperatingSystemTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveOperatingSystemTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveOperatingSystemTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveOperatingSystemTag
    target = OperatingSystemTarget()
    mothers = (FailedRemoveSystemComponentTag, OperatingSystemTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "operatingSystemTagsError",
        "event": "failed remove operating system tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove operating system tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove operating system tag error"
    }
