"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventAttributeNotConform
    target = EventTarget()
    mothers = (ClassAttributeNotConform, EventError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "eventError",
        "event": "event attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of event attribute not conform error",
        "classDescription": "class contained all basic information/functinality of an event attribute not conform error"
    }
