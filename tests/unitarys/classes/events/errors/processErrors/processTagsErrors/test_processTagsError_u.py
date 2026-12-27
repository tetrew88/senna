"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processTagsErrors.processTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessTagsError
    target = ProcessTarget()
    mothers = (ClassTagsError, ProcessError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "processTagsError",
        "event": "process tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of process tags error",
        "classDescription": "class contained all basic information/functinality of all process tags error of the core"
    }
