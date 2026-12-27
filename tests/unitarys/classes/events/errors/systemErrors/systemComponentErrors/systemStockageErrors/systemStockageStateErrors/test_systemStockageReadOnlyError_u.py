"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageReadOnlyError
    target = SystemStockageTarget()
    mothers = (SystemComponentReadOnlyError, FolderReadOnlyError, SystemStockageStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemStockageStateError",
        "event": "system stockage read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of system stockage read only error",
        "classDescription": "class contained all basic information/functinality of a system stockage read only error"
    }
