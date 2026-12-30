"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedCloneElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageLifeCycleError,)
    defaultValues = {
        "eventType": "elementStorageLifeCycleError",
        "event": "failed clone element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone element storage error",
        "classDescription": "class contained all basic information/functinality of a failed clone element storage error"
    }