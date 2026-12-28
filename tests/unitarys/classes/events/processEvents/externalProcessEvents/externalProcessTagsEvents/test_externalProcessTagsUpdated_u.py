"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessTagsEvents.externalProcessTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessTagsUpdated
    target = ExternalProcessTarget()
    mothers = (ProcessTagsUpdated, ExternalProcessTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "externalProcessTagsEvent",
        "event": "external process tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process tags updated event",
        "classDescription": "class contained all basic information/functinality of an external process tags updated event"
    }
