"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedCheckSystemStockageConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSystemStockageConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemStockageConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSystemStockageConformity
    target = SystemStockageTarget()
    mothers = (FailedCheckSystemComponentConformity, FailedCheckFolderConformity, SystemStockageStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStockageStateError",
        "event": "failed check system stockage conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system stockage conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check system stockage conformity error"
    }
