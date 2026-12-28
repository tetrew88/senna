"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessRefreshed import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessRefreshed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessRefreshed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessRefreshed
    target = SennaProcessTarget()
    mothers = (ProcessRefreshed, SennaProcessLifeCycleEvent)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleEvent",
        "event": "senna process refreshed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process refreshed event",
        "classDescription": "class contained all basic information/functinality of a senna process refreshed event"
    }
