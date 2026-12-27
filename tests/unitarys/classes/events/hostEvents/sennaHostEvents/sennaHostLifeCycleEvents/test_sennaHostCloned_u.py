"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostCloned import *
from tests.commons.commonOperationTests_u import *

class Test_sennaHostCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the SennaHostCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = SennaHostCloned
    target = SennaHostTarget()
    mothers = (HostCloned, SennaHostLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "sennaHostLifeCycleEvent",
        "event": "senna host cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host cloned event",
        "classDescription": "class contained all basic information/functinality of a senna host cloned event"
    }
