"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerCloned import *
from tests.commons.commonOperationTests_u import *

class Test_elementManagerCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ElementManagerCloned
    target = ElementManagerTarget()
    mothers = (ElementManagerLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "elementManagerLifeCycleEvent",
        "event": "element manager cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager cloned event",
        "classDescription": "class contained all basic information/functinality of an element manager cloned event"
    }