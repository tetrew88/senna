"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_classSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassSourceNameUpdated
    target = MainClassTarget()
    mothers = (ClassMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "classMetadataEvent",
        "event": "class source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class source name updated event",
        "classDescription": "class contained all basic information/functinality of a class source name updated event"
    }
