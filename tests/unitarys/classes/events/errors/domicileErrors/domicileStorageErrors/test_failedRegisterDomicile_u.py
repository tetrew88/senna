"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.failedRegisterDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterDomicile
    target = DomicileTarget()
    mothers = (DomicileStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "domicileStorageError",
        "event": "failed register domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register domicile error",
        "classDescription": "class contained all basic information/functinality of a failed register domicile error"
    }