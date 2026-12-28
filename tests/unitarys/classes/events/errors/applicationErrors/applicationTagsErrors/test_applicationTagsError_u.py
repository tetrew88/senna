"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationTagsErrors.applicationTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationTagsError
    target = ApplicationTarget()
    mothers = (ClassTagsError, ApplicationError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "applicationTagsError",
        "event": "application tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of application tags error",
        "classDescription": "class contained all basic information/functinality of all application tags error of the core"
    }
