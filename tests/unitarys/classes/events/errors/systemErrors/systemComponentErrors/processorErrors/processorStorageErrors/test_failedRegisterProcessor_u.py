"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedRegisterProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterProcessor
    target = ProcessorTarget()
    mothers = (FailedRegisterSystemComponent, ProcessorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "processorStorageError",
        "event": "failed register processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register processor error",
        "classDescription": "class contained all basic information/functinality of a failed register processor error"
    }
