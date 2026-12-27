"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedUnregisterProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterProcessor
    target = ProcessorTarget()
    mothers = (FailedUnregisterSystemComponent, ProcessorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "processorStorageError",
        "event": "failed unregister processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister processor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister processor error"
    }
