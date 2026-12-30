"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageSerializationErrors.failedSerializeElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "elementStorageSerializationError",
        "event": "failed serialize element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize element storage error",
        "classDescription": "class contained all basic information/functinality of a failed serialize element storage error"
    }