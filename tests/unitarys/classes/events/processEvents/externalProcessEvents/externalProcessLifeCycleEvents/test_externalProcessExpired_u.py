"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessExpired
    target = ExternalProcessTarget()
    mothers = (ProcessExpired, ExternalProcessLifeCycleEvent)
    defaultValues = {
        "eventType": "externalProcessLifeCycleEvent",
        "event": "external process expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process expired event",
        "classDescription": "class contained all basic information/functinality of an external process expired event"
    }
