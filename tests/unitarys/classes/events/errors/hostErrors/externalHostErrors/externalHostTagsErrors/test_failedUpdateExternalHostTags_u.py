"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostTagsErrors.failedUpdateExternalHostTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExternalHostTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExternalHostTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExternalHostTags
    target = ExternalHostTarget()
    mothers = (FailedUpdateHostTags, ExternalHostTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "externalHostTagsError",
        "event": "failed update external host tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update external host tags error",
        "classDescription": "class contained all basic information/functinality of a failed update external host tags error"
    }
