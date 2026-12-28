"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessDescriptionUpdated
    target = SennaProcessTarget()
    mothers = (ProcessDescriptionUpdated, SennaProcessMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "sennaProcessMetadataEvent",
        "event": "senna process description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process description updated event",
        "classDescription": "class contained all basic information/functinality of a senna process description updated event"
    }
