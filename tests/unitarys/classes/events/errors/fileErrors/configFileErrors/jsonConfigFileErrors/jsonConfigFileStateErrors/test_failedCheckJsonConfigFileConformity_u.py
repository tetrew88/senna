"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedCheckJsonConfigFileConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonConfigFileConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonConfigFileConformity
    target = JsonConfigFileTarget()
    mothers = (FailedCheckJsonFileConformity, FailedCheckConfigFileConformity, JsonConfigFileStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonConfigFileStateError",
        "event": "failed check json config file conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json config file conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check json config file conformity error"
    }
