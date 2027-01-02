"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.failedLoadPerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadPerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadPerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadPerson
    target = PersonTarget()
    mothers = (PersonStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "personStorageError",
        "event": "failed load person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load person error",
        "classDescription": "class contained all basic information/functinality of a failed load person error"
    }
