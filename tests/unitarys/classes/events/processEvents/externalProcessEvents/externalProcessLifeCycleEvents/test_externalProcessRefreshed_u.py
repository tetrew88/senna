"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessRefreshed import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessRefreshed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessRefreshed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessRefreshed
    target = ExternalProcessTarget()
    mothers = (ProcessRefreshed, ExternalProcessLifeCycleEvent)
    defaultValues = {
        "eventType": "externalProcessLifeCycleEvent",
        "event": "external process refreshed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process refreshed event",
        "classDescription": "class contained all basic information/functinality of an external process refreshed event"
    }
