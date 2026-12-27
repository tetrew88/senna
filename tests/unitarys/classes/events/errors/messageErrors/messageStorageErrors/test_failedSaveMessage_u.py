"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStorageErrors.failedSaveMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveMessage
    target = MessageTarget()
    mothers = (MessageStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "messageStorageError",
        "event": "failed save message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save message error",
        "classDescription": "class contained all basic information/functinality of a failed save message error"
    }
