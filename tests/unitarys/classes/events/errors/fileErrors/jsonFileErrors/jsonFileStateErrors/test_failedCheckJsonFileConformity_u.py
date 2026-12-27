"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedCheckJsonFileConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonFileConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonFileConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonFileConformity
    target = JsonFileTarget()
    mothers = (FailedCheckFileConformity, JsonFileStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonFileStateError",
        "event": "failed check json file conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json file conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check json file conformity error"
    }
