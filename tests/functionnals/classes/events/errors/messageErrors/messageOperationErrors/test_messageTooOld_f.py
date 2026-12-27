"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.messageTooOld import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageTooOld_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageTooOld

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageTooOld
    target = MessageTarget()
