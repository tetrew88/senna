"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.elementStorageAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageAccessError
    target = ElementStorageTarget()
    mothers = (ClassAccessError, ElementStorageError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "elementStorageAccessError",
        "event": "element storage access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of element storage access error",
        "classDescription": "class contained all basic information/functinality of all element storage access error of the core"
    }