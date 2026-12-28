"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStorageErrors.applicationStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationStorageError
    target = ApplicationTarget()
    mothers = (ClassStorageError, ApplicationError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "applicationStorageError",
        "event": "application storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of application storage error",
        "classDescription": "class contained all basic information/functinality of all application storage error of the core"
    }
