"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageSerializationErrors.failedDeserializeSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedDeserializeSystemComponent, FailedDeserializeFolder, SystemStockageSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemStockageSerializationError",
        "event": "failed deserialize system stockage",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize system stockage error"
    }
