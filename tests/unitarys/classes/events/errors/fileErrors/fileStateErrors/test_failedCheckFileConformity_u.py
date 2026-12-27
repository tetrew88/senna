"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedCheckFileConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckFileConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFileConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckFileConformity
    target = FileTarget()
    mothers = (FileStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "fileStateError",
        "event": "failed check file conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check file conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check file conformity error"
    }
