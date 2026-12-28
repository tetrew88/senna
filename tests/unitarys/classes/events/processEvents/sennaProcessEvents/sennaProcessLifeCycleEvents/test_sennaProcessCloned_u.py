"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessCloned import *
from tests.commons.commonOperationTests_u import *

class Test_sennaProcessCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = SennaProcessCloned
    target = SennaProcessTarget()
    mothers = (ProcessCloned, SennaProcessLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "sennaProcessLifeCycleEvent",
        "event": "senna process cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process cloned event",
        "classDescription": "class contained all basic information/functinality of a senna process cloned event"
    }
