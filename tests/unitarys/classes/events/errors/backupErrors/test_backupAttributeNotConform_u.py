"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupAttributeNotConform
    target = BackupTarget()
    mothers = (ClassAttributeNotConform, BackupError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "backupError",
        "event": "backup attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of backup attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a backup attribute not conform error"
    }
