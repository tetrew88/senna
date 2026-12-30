"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedAddDomicilePlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddDomicilePlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddDomicilePlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddDomicilePlace
    target = DomicileTarget()
    mothers = (DomicileOperationError,)
    defaultValues = {
        "domicileAction": "addPlace",
        "domicileAttributeName": "domicilePlaces",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationError",
        "event": "failed add domicile place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add domicile place error",
        "classDescription": "class contained all basic information/functinality of a failed add domicile place error"
    }