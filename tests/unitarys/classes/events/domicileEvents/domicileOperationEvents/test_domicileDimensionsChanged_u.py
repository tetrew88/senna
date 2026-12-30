"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileDimensionsChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileDimensionsChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileDimensionsChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileDimensionsChanged
    target = DomicileTarget()
    mothers = (DomicileOperationEvent,)
    defaultValues = {
        "domicileAction": "changeDimensions",
        "domicileAttributeName": "",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationEvent",
        "event": "domicile dimensions changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile dimensions changed event",
        "classDescription": "class contained all basic information/functinality of a domicile dimensions changed event"
    }