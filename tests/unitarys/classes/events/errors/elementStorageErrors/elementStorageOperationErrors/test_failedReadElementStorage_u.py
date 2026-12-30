"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageOperationErrors.failedReadElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageOperationError,)
    defaultValues = {
        "elementStorageAction": "read",
        "eventType": "elementStorageOperationError",
        "event": "failed read element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read element storage error",
        "classDescription": "class contained all basic information/functinality of a failed read element storage error"
    }