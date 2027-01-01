"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedCheckNotificationConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckNotificationConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNotificationConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckNotificationConformity
    target = NotificationTarget()
    mothers = (NotificationStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "notificationStateError",
        "event": "failed check notification conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check notification conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check notification conformity error"
    }
