"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedUpdateElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageLifeCycleError,)
    defaultValues = {
        "eventType": "elementStorageLifeCycleError",
        "event": "failed update element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update element storage error",
        "classDescription": "class contained all basic information/functinality of a failed update element storage error"
    }