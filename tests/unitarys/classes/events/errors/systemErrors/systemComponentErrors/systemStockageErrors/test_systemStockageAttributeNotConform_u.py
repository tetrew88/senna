"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageAttributeNotConform
    target = SystemStockageTarget()
    mothers = (SystemComponentAttributeNotConform, FolderAttributeNotConform, SystemStockageError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "systemStockageError",
        "event": "system stockage attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of system stockage attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a system stockage attribute not conform error"
    }
