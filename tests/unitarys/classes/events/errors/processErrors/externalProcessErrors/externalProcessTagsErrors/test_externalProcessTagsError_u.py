"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessTagsErrors.externalProcessTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessTagsError
    target = ExternalProcessTarget()
    mothers = (ProcessTagsError, ExternalProcessError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "externalProcessTagsError",
        "event": "external process tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of external process tags error",
        "classDescription": "class contained all basic information/functinality of all external process tags error of the core"
    }
