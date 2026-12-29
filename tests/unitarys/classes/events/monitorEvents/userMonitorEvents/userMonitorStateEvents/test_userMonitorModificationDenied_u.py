"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorModificationDenied
    target = UserMonitorTarget()
    mothers = (MonitorModificationDenied, UserMonitorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "userMonitorStateEvent",
        "event": "user monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of user monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of a user monitor modification denied event"
    }
