"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostTagsErrors.externalHostTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostTagsError
    target = ExternalHostTarget()
    mothers = (HostTagsError, ExternalHostError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "externalHostTagsError",
        "event": "external host tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of external host tags error",
        "classDescription": "class contained all basic information/functinality of all external host tags error of the core"
    }
