"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessTagsEvents.externalProcessTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessTagRemoved
    target = ExternalProcessTarget()
    mothers = (ProcessTagRemoved, ExternalProcessTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "externalProcessTagsEvent",
        "event": "external process tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process tag removed event",
        "classDescription": "class contained all basic information/functinality of an external process tag removed event"
    }
