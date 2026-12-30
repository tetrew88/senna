"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileDimensions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeDomicileDimensions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeDomicileDimensions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeDomicileDimensions
    target = DomicileTarget()
    mothers = (DomicileOperationError,)
    defaultValues = {
        "domicileAction": "changeDimensions",
        "domicileAttributeName": "",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationError",
        "event": "failed change domicile dimensions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change domicile dimensions error",
        "classDescription": "class contained all basic information/functinality of a failed change domicile dimensions error"
    }