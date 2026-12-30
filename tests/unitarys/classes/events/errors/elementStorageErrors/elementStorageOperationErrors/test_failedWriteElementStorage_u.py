"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageOperationErrors.failedWriteElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWriteElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWriteElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWriteElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageOperationError,)
    defaultValues = {
        "elementStorageAction": "write",
        "eventType": "elementStorageOperationError",
        "event": "failed write element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed write element storage error",
        "classDescription": "class contained all basic information/functinality of a failed write element storage error"
    }