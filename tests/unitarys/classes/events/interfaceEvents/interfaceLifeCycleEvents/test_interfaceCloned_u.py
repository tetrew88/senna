"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceCloned import *
from tests.commons.commonOperationTests_u import *

class Test_interfaceCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the InterfaceCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = InterfaceCloned
    target = InterfaceTarget()
    mothers = (InterfaceLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "interfaceLifeCycleEvent",
        "event": "interface cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface cloned event",
        "classDescription": "class contained all basic information/functinality of an interface cloned event"
    }
