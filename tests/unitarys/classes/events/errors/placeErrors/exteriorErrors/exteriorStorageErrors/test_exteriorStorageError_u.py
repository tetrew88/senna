"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStorageErrors.exteriorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorStorageError
    target = ExteriorTarget()
    mothers = (PlaceStorageError, ExteriorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "exteriorStorageError",
        "event": "exterior storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of exterior storage error",
        "classDescription": "class contained all basic information/functinality of all exterior storage error of the core"
    }