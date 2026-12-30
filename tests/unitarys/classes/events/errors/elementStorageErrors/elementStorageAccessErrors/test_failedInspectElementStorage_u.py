"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.failedInspectElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "elementStorageAccessError",
        "event": "failed inspect element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect element storage error",
        "classDescription": "class contained all basic information/functinality of a failed inspect element storage error"
    }