"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStorageErrors.failedLoadMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadMessage
    target = MessageTarget()
    mothers = (MessageStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "messageStorageError",
        "event": "failed load message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load message error",
        "classDescription": "class contained all basic information/functinality of a failed load message error"
    }
