"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessDescriptionUpdated
    target = ProcessTarget()
    mothers = (ProcessMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "processMetadataEvent",
        "event": "process description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process description updated event",
        "classDescription": "class contained all basic information/functinality of a process description updated event"
    }
