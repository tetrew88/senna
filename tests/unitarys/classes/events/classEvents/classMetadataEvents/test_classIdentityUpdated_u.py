"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_classIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassIdentityUpdated
    target = MainClassTarget()
    mothers = (ClassMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "classMetadataEvent",
        "event": "class identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class identity updated event",
        "classDescription": "class contained all basic information/functinality of a class identity updated event"
    }
