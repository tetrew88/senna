"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileFiles import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeDomicileFiles_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeDomicileFiles

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeDomicileFiles
    target = DomicileTarget()
    mothers = (DomicileOperationError,)
    defaultValues = {
        "domicileAction": "changeFiles",
        "domicileAttributeName": "",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationError",
        "event": "failed change domicile files",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change domicile files error",
        "classDescription": "class contained all basic information/functinality of a failed change domicile files error"
    }