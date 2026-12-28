"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessTagsErrors.sennaProcessTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessTagsError
    target = SennaProcessTarget()
    mothers = (ProcessTagsError, SennaProcessError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "sennaProcessTagsError",
        "event": "senna process tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of senna process tags error",
        "classDescription": "class contained all basic information/functinality of all senna process tags error of the core"
    }
