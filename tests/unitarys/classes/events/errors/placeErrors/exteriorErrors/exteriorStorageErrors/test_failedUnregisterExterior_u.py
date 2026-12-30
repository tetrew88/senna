"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.failedUnregisterExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterExterior
    target = ExteriorTarget()
    mothers = (FailedUnregisterPlace, ExteriorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "exteriorStorageError",
        "event": "failed unregister exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister exterior error",
        "classDescription": "class contained all basic information/functinality of a failed unregister exterior error"
    }