"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.failedCheckMods import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckMods_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMods

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckMods
    target = ModMonitorTarget()
    mothers = (FailedExecuteMonitorCheck, ModMonitorOperationError)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "modMonitorOperationError",
        "event": "failed check mods",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check mods error",
        "classDescription": "class contained all basic information/functinality of a failed check mods error"
    }
