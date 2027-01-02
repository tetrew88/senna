"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceSourceNameUpdated
    target = InterfaceTarget()
    mothers = (InterfaceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "interfaceMetadataEvent",
        "event": "interface source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface source name updated event",
        "classDescription": "class contained all basic information/functinality of an interface source name updated event"
    }
