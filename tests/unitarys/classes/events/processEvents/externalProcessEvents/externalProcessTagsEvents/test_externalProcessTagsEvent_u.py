"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessTagsEvents.externalProcessTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessTagsEvent
    target = ExternalProcessTarget()
    mothers = (ProcessTagsEvent, ExternalProcessEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "externalProcessTagsEvent",
        "event": "external process tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process tags event",
        "classDescription": "class contained all basic information/functinality of an external process tags event"
    }
