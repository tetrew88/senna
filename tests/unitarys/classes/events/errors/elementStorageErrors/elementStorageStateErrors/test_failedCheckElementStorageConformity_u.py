"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedCheckElementStorageConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckElementStorageConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckElementStorageConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckElementStorageConformity
    target = ElementStorageTarget()
    mothers = (ElementStorageStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementStorageStateError",
        "event": "failed check element storage conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check element storage conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check element storage conformity error"
    }