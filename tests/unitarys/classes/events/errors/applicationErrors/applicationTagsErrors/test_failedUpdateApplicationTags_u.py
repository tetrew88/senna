"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationTagsErrors.failedUpdateApplicationTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateApplicationTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateApplicationTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateApplicationTags
    target = ApplicationTarget()
    mothers = (ApplicationTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "applicationTagsError",
        "event": "failed update application tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update application tags error",
        "classDescription": "class contained all basic information/functinality of a failed update application tags error"
    }
