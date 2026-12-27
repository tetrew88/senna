"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStorageErrors.messageStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageStorageError
    target = MessageTarget()
