"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.messageTooOld import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageTooOld_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageTooOld

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageTooOld
    target = MessageTarget()
