"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostTagsErrors.failedAddExternalHostTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddExternalHostTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddExternalHostTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddExternalHostTag
    target = ExternalHostTarget()
    mothers = (FailedAddHostTag, ExternalHostTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "externalHostTagsError",
        "event": "failed add external host tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add external host tag error",
        "classDescription": "class contained all basic information/functinality of a failed add external host tag error"
    }
