"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStorageErrors.failedUnregisterApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterApplication
    target = ApplicationTarget()
    mothers = (ApplicationStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "applicationStorageError",
        "event": "failed unregister application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister application error",
        "classDescription": "class contained all basic information/functinality of a failed unregister application error"
    }
