"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageError
    target = SystemStockageTarget()
    mothers = (SystemStockageEvent, SystemComponentError, FolderError)
    defaultValues = {
        "eventType": "systemStockageError",
        "event": "system stockage error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage error",
        "classDescription": "class contained all basic information/functinality of all system stockage error of the core"
    }
