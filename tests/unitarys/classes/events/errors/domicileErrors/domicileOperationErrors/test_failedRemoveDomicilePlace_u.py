"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedRemoveDomicilePlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveDomicilePlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveDomicilePlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveDomicilePlace
    target = DomicileTarget()
    mothers = (DomicileOperationError,)
    defaultValues = {
        "domicileAction": "removePlace",
        "domicileAttributeName": "domicilePlaces",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationError",
        "event": "failed remove domicile place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove domicile place error",
        "classDescription": "class contained all basic information/functinality of a failed remove domicile place error"
    }