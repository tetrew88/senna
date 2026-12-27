"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedCheckProcessorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProcessorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProcessorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProcessorConformity
    target = ProcessorTarget()
    mothers = (FailedCheckSystemComponentConformity, ProcessorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "processorStateError",
        "event": "failed check processor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check processor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check processor conformity error"
    }
