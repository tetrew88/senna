"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessSourceNameUpdated
    target = ProcessTarget()
    mothers = (ProcessMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "processMetadataEvent",
        "event": "process source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process source name updated event",
        "classDescription": "class contained all basic information/functinality of a process source name updated event"
    }
