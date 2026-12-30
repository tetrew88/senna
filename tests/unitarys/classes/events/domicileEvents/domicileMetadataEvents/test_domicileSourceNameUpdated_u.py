"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileMetadataEvents.domicileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileSourceNameUpdated
    target = DomicileTarget()
    mothers = (DomicileMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "domicileMetadataEvent",
        "event": "domicile source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile source name updated event",
        "classDescription": "class contained all basic information/functinality of a domicile source name updated event"
    }