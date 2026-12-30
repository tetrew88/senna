"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.domicilePlaceAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicilePlaceAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicilePlaceAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicilePlaceAlreadyExists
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
        "event": "domicile place already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of domicile place already exists error",
        "classDescription": "class contained all basic information/functinality of a domicile place already exists error"
    }