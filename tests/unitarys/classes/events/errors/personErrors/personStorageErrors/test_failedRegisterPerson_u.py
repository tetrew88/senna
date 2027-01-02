"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.failedRegisterPerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterPerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterPerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterPerson
    target = PersonTarget()
    mothers = (PersonStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "personStorageError",
        "event": "failed register person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register person error",
        "classDescription": "class contained all basic information/functinality of a failed register person error"
    }
