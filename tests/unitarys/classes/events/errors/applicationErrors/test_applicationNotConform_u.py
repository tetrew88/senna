"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationNotConform
    target = ApplicationTarget()
    mothers = (ClassNotConform, ApplicationError)
    defaultValues = {
        "eventType": "applicationError",
        "event": "application not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of application not conform error",
        "classDescription": "class contained all basic information/functinality of an application not conform error"
    }
