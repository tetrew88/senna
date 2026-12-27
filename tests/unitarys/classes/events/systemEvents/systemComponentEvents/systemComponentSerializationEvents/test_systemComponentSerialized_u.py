"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentSerializationEvents.systemComponentSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentSerialized
    target = SystemComponentTarget()
    mothers = (SystemComponentSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemComponentSerializationEvent",
        "event": "system component serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component serialized event",
        "classDescription": "class contained all basic information/functinality of a system component serialized event"
    }
