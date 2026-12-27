"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.messageAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageAccessError
    target = MessageTarget()
