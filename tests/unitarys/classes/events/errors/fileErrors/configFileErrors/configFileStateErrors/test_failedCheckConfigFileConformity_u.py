"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedCheckConfigFileConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckConfigFileConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckConfigFileConformity
    target = ConfigFileTarget()
    mothers = (FailedCheckFileConformity, ConfigFileStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "configFileStateError",
        "event": "failed check config file conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check config file conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check config file conformity error"
    }
