"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.elementStorageAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageAccessDenied
    target = ElementStorageTarget()
    mothers = (ElementStorageAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "elementStorageAccessError",
        "event": "element storage access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of element storage access denied error",
        "classDescription": "class contained all basic information/functinality of an element storage access denied error"
    }