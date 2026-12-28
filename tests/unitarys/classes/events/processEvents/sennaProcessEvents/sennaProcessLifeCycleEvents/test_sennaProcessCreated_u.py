"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessCreated
    target = SennaProcessTarget()
    mothers = (ProcessCreated, SennaProcessLifeCycleEvent)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleEvent",
        "event": "senna process created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process created event",
        "classDescription": "class contained all basic information/functinality of a senna process created event"
    }
