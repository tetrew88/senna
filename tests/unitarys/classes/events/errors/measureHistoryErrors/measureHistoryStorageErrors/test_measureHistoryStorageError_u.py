"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.measureHistoryStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryStorageError
    target = MeasureHistoryTarget()
    mothers = (ClassStorageError, MeasureHistoryError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "measureHistoryStorageError",
        "event": "measure history storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of measure history storage error",
        "classDescription": "class contained all basic information/functinality of all measure history storage error of the core"
    }
