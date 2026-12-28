"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modSerializationErrors.failedSerializeMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeMod
    target = ModTarget()
    mothers = (ModSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "modSerializationError",
        "event": "failed serialize mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize mod error",
        "classDescription": "class contained all basic information/functinality of a failed serialize mod error"
    }
