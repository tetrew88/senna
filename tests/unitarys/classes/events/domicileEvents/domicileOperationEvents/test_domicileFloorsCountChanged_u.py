"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileFloorsCountChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileFloorsCountChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileFloorsCountChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileFloorsCountChanged
    target = DomicileTarget()
    mothers = (DomicileOperationEvent,)
    defaultValues = {
        "domicileAction": "changeFloorsCount",
        "domicileAttributeName": "domicileFloorsCount",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationEvent",
        "event": "domicile floors count changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile floors count changed event",
        "classDescription": "class contained all basic information/functinality of a domicile floors count changed event"
    }