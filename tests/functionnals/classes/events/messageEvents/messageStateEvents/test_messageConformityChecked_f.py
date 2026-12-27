"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageConformityChecked
    target = MessageTarget()
