"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceTagsEvents.interfaceTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceTagsUpdated
    target = InterfaceTarget()
    mothers = (InterfaceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "interfaceTagsEvent",
        "event": "interface tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface tags updated event",
        "classDescription": "class contained all basic information/functinality of an interface tags updated event"
    }
