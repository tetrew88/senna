"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationReadOnlyError
    target = NotificationTarget()
    mothers = (NotificationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "notificationStateError",
        "event": "notification read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of notification read only error",
        "classDescription": "class contained all basic information/functinality of a notification read only error"
    }
