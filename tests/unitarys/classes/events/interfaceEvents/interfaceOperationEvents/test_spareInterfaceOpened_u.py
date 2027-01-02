"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.spareInterfaceOpened import *
from tests.commons.commonTargetEventTests_u import *

class Test_spareInterfaceOpened_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SpareInterfaceOpened

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SpareInterfaceOpened
    target = InterfaceTarget()
    mothers = (InterfaceOperationEvent,)
    defaultValues = {
        "interfaceAction": "replace",
        "eventType": "interfaceOperationEvent",
        "event": "spare interface opened",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of spare interface opened event",
        "classDescription": "class contained all basic information/functinality of an spare interface opened event"
    }
