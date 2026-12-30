"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicilePlaceRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicilePlaceRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicilePlaceRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicilePlaceRemoved
    target = DomicileTarget()
    mothers = (DomicileOperationEvent,)
    defaultValues = {
        "domicileAction": "removePlace",
        "domicileAttributeName": "domicilePlaces",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationEvent",
        "event": "domicile place removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile place removed event",
        "classDescription": "class contained all basic information/functinality of a domicile place removed event"
    }