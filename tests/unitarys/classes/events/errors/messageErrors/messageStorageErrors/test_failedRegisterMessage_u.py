"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStorageErrors.failedRegisterMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterMessage
    target = MessageTarget()
    mothers = (MessageStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "messageStorageError",
        "event": "failed register message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register message error",
        "classDescription": "class contained all basic information/functinality of a failed register message error"
    }
