"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.failedUnregisterDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterDomicile
    target = DomicileTarget()
    mothers = (DomicileStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "domicileStorageError",
        "event": "failed unregister domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister domicile error",
        "classDescription": "class contained all basic information/functinality of a failed unregister domicile error"
    }