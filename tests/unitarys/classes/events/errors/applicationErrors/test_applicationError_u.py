"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationError
    target = ApplicationTarget()
    mothers = (ApplicationEvent, ClassError)
    defaultValues = {
        "eventType": "applicationError",
        "event": "application error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application error",
        "classDescription": "class contained all basic information/functinality of all application error of the core"
    }
