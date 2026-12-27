"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageSerializationErrors.failedSerializeSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedSerializeSystemComponent, FailedSerializeFolder, SystemStockageSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemStockageSerializationError",
        "event": "failed serialize system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed serialize system stockage error"
    }
