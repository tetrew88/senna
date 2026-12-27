"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageNotConform
    target = MessageTarget()
