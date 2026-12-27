"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageSerializationErrors.systemStockageSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageSerializationError
    target = SystemStockageTarget()
    mothers = (SystemComponentSerializationError, FolderSerializationError, SystemStockageError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemStockageSerializationError",
        "event": "system stockage serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system stockage serialization error",
        "classDescription": "class contained all basic information/functinality of a system stockage serialization error"
    }
