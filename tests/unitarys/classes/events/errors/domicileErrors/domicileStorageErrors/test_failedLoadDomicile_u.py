"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.failedLoadDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadDomicile
    target = DomicileTarget()
    mothers = (DomicileStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "domicileStorageError",
        "event": "failed load domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load domicile error",
        "classDescription": "class contained all basic information/functinality of a failed load domicile error"
    }