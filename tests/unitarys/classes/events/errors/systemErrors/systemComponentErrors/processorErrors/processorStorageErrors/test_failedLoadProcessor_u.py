"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedLoadProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadProcessor
    target = ProcessorTarget()
    mothers = (FailedLoadSystemComponent, ProcessorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "processorStorageError",
        "event": "failed load processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load processor error",
        "classDescription": "class contained all basic information/functinality of a failed load processor error"
    }
