"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessTagsErrors.failedUpdateExternalProcessTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExternalProcessTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExternalProcessTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExternalProcessTags
    target = ExternalProcessTarget()
    mothers = (FailedUpdateProcessTags, ExternalProcessTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "externalProcessTagsError",
        "event": "failed update external process tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update external process tags error",
        "classDescription": "class contained all basic information/functinality of a failed update external process tags error"
    }
