"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageSerializationErrors.failedDeserializeElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "elementStorageSerializationError",
        "event": "failed deserialize element storage",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize element storage error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize element storage error"
    }