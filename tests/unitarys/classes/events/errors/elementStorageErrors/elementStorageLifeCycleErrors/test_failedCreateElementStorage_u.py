"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedCreateElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageLifeCycleError,)
    defaultValues = {
        "eventType": "elementStorageLifeCycleError",
        "event": "failed create element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create element storage error",
        "classDescription": "class contained all basic information/functinality of a failed create element storage error"
    }