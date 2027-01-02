"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.failedUnregisterPerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterPerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterPerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterPerson
    target = PersonTarget()
    mothers = (PersonStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "personStorageError",
        "event": "failed unregister person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister person error",
        "classDescription": "class contained all basic information/functinality of a failed unregister person error"
    }
