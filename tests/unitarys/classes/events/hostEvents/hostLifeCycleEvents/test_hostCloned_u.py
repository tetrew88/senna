"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostCloned import *
from tests.commons.commonOperationTests_u import *

class Test_hostCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the HostCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = HostCloned
    target = HostTarget()
    mothers = (HostLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "hostLifeCycleEvent",
        "event": "host cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host cloned event",
        "classDescription": "class contained all basic information/functinality of a host cloned event"
    }
