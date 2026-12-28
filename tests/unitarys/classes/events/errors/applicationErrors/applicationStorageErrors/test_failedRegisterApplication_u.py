"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStorageErrors.failedRegisterApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterApplication
    target = ApplicationTarget()
    mothers = (ApplicationStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "applicationStorageError",
        "event": "failed register application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register application error",
        "classDescription": "class contained all basic information/functinality of a failed register application error"
    }
