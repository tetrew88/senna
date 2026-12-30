"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedInitializeElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageLifeCycleError,)
    defaultValues = {
        "eventType": "elementStorageLifeCycleError",
        "event": "failed initialize element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize element storage error",
        "classDescription": "class contained all basic information/functinality of a failed initialize element storage error"
    }