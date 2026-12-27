"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedCheckMessageConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckMessageConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMessageConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckMessageConformity
    target = MessageTarget()
    mothers = (MessageStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "messageStateError",
        "event": "failed check message conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check message conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check message conformity error"
    }
