"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.applicationLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationLifeCycleError
    target = ApplicationTarget()
    mothers = (ClassLifeCycleError, ApplicationError)
    defaultValues = {
        "eventType": "applicationLifeCycleError",
        "event": "application life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of application life cycle error",
        "classDescription": "class contained all basic information/functinality of all application life cycle error of the core"
    }
