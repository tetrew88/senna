"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.messageAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageAccessError
    target = MessageTarget()
