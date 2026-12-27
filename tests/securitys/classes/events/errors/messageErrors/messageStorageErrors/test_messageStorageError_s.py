"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStorageErrors.messageStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageStorageError
    target = MessageTarget()
