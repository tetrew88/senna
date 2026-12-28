"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStorageErrors.failedLoadApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadApplication
    target = ApplicationTarget()
    mothers = (ApplicationStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "applicationStorageError",
        "event": "failed load application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load application error",
        "classDescription": "class contained all basic information/functinality of a failed load application error"
    }
