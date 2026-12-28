"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStorageErrors.failedSaveApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveApplication
    target = ApplicationTarget()
    mothers = (ApplicationStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "applicationStorageError",
        "event": "failed save application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save application error",
        "classDescription": "class contained all basic information/functinality of a failed save application error"
    }
