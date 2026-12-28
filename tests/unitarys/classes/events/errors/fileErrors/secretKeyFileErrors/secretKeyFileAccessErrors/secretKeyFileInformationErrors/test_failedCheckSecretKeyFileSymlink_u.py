"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileSymlink import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSecretKeyFileSymlink_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyFileSymlink

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSecretKeyFileSymlink
    target = SecretKeyFileTarget()
    mothers = (FailedCheckFileSymlink, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "secretKeyFileInformationError",
        "event": "failed check secret key file symlink",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key file symlink error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key file symlink error"
    }
