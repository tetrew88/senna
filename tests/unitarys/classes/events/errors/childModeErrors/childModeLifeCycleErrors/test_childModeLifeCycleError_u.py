"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.childModeLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeLifeCycleError
    target = ChildModeTarget()
    mothers = (ClassLifeCycleError, ChildModeError)
    defaultValues = {
        "eventType": "childModeLifeCycleError",
        "event": "child mode life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of child mode life cycle error",
        "classDescription": "class contained all basic information/functinality of all child mode life cycle error of the core"
    }
