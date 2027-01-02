"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.failedSavePerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSavePerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSavePerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSavePerson
    target = PersonTarget()
    mothers = (PersonStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "personStorageError",
        "event": "failed save person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save person error",
        "classDescription": "class contained all basic information/functinality of a failed save person error"
    }
