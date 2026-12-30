"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageOperationErrors.failedOpenElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedOpenElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedOpenElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedOpenElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageOperationError,)
    defaultValues = {
        "elementStorageAction": "open",
        "eventType": "elementStorageOperationError",
        "event": "failed open element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed open element storage error",
        "classDescription": "class contained all basic information/functinality of a failed open element storage error"
    }