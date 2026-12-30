"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.failedLoadExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadExterior
    target = ExteriorTarget()
    mothers = (FailedLoadPlace, ExteriorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "exteriorStorageError",
        "event": "failed load exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load exterior error",
        "classDescription": "class contained all basic information/functinality of a failed load exterior error"
    }