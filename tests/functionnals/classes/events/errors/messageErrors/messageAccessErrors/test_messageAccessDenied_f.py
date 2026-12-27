"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.messageAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageAccessDenied
    target = MessageTarget()
