"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStorageErrors.failedUnregisterMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterMessage
    target = MessageTarget()
    mothers = (MessageStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "messageStorageError",
        "event": "failed unregister message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister message error",
        "classDescription": "class contained all basic information/functinality of a failed unregister message error"
    }
