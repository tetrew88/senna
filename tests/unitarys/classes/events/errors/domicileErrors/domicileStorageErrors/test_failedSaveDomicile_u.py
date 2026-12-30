"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.failedSaveDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveDomicile
    target = DomicileTarget()
    mothers = (DomicileStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "domicileStorageError",
        "event": "failed save domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save domicile error",
        "classDescription": "class contained all basic information/functinality of a failed save domicile error"
    }