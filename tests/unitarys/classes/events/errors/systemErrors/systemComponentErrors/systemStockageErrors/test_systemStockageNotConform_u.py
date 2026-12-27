"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageNotConform
    target = SystemStockageTarget()
    mothers = (SystemComponentNotConform, FolderNotConform, SystemStockageError)
    defaultValues = {
        "eventType": "systemStockageError",
        "event": "system stockage not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of system stockage not conform error",
        "classDescription": "class contained all basic information/functinality of a system stockage not conform error"
    }
