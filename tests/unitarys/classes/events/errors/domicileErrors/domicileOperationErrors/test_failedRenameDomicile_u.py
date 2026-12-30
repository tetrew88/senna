"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedRenameDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameDomicile
    target = DomicileTarget()
    mothers = (DomicileOperationError,)
    defaultValues = {
        "domicileAction": "rename",
        "domicileAttributeName": "domicileName",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationError",
        "event": "failed rename domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename domicile error",
        "classDescription": "class contained all basic information/functinality of a failed rename domicile error"
    }