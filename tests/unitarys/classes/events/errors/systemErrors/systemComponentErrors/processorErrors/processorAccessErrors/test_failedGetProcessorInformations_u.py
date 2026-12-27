"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedGetProcessorInformations import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetProcessorInformations_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetProcessorInformations

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetProcessorInformations
    target = ProcessorTarget()
    mothers = (FailedGetSystemComponentInformations, ProcessorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "processorAccessError",
        "event": "failed get processor informations",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get processor informations error",
        "classDescription": "class contained all basic information/functinality of a failed get processor informations error"
    }
