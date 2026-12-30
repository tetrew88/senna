"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.failedSaveExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveExterior
    target = ExteriorTarget()
    mothers = (FailedSavePlace, ExteriorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "exteriorStorageError",
        "event": "failed save exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save exterior error",
        "classDescription": "class contained all basic information/functinality of a failed save exterior error"
    }