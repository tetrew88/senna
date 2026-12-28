"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessTagsEvents.externalProcessTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessTagAdded
    target = ExternalProcessTarget()
    mothers = (ProcessTagAdded, ExternalProcessTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "externalProcessTagsEvent",
        "event": "external process tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process tag added event",
        "classDescription": "class contained all basic information/functinality of an external process tag added event"
    }
