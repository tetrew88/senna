"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostTagsErrors.failedRemoveExternalHostTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveExternalHostTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveExternalHostTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveExternalHostTag
    target = ExternalHostTarget()
    mothers = (FailedRemoveHostTag, ExternalHostTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "externalHostTagsError",
        "event": "failed remove external host tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove external host tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove external host tag error"
    }
