"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.messageAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageAccessDenied
    target = MessageTarget()
