"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStorageErrors.messageStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageStorageError
    target = MessageTarget()
    mothers = (ClassStorageError, MessageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "messageStorageError",
        "event": "message storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of message storage error",
        "classDescription": "class contained all basic information/functinality of all message storage error of the core"
    }
