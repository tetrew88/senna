"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.systemStockageLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageLifeCycleError
    target = SystemStockageTarget()
    mothers = (SystemComponentLifeCycleError, FolderLifeCycleError, SystemStockageError)
    defaultValues = {
        "eventType": "systemStockageLifeCycleError",
        "event": "system stockage life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system stockage life cycle error",
        "classDescription": "class contained all basic information/functinality of a system stockage life cycle error"
    }
