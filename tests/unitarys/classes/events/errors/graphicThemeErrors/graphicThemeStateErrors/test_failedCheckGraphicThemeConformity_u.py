"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedCheckGraphicThemeConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckGraphicThemeConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckGraphicThemeConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckGraphicThemeConformity
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "graphicThemeStateError",
        "event": "failed check graphic theme conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check graphic theme conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check graphic theme conformity error"
    }
