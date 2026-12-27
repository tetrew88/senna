"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileCloned import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedFileCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = EncryptedFileCloned
    target = EncryptedFileTarget()
    mothers = (FileCloned, EncryptedFileLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "encryptedFileLifeCycleEvent",
        "event": "encrypted file cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file cloned event",
        "classDescription": "class contained all basic information/functinality of an encrypted file cloned event"
    }
